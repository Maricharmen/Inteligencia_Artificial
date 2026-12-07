# Agente de teoría de números

Proyecto final del curso de Inteligencia Artificial: un sistema **RAG** con un **agente** que responde preguntas de teoría de
números con evidencia de un corpus, hace los cálculos con **SymPy** y
verifica demostraciones con **Lean 4 + Mathlib**.

| Capa | Tecnología | Rol |
|---|---|---|
| UI | Streamlit | Cargar documentos, preguntar, demostrar, calculadora |
| API | FastAPI | `/health`, `/ingest`, `/query`, `/formalize`, `/prove`, `/calc`, `/tools` |
| Índice | ChromaDB (persistente) | Colecciones `teoria` y `lean_lemas` |
| Embeddings | Google AI (`gemini-embedding-001`) | Mismo modelo para chunks y preguntas |
| Generación | Gemini (`gemini-3.6-flash`) | Respuestas en español con citas `[n]`; en el agente, elige la herramienta de cada paso |
| Cálculo | SymPy | Todos los números que reporta el agente |
| Verificación | Lean 4 + Mathlib | Juez de las demostraciones |

```
Streamlit (8501) ── HTTP ──> FastAPI (8000)
                               ├── Google AI → embeddings y Gemini
                               ├── ChromaDB  → k-NN sobre teoria / lean_lemas
                               ├── SymPy     → herramientas de cálculo
                               └── Lean 4    → lake env lean (subproceso)
```

## Estructura

```
app/
  main.py config.py schemas.py
  rag/    chunk.py embed.py store.py ingest.py generate.py
  agent/  formalize.py prompt.py parse.py loop.py
  tools/  calc.py (SymPy) lean_check.py (Lean)
ui/streamlit_app.py
data/teoria/  data/lean/  data/FUENTES.md
scripts/      descargar_raji.py  calibrar_umbral.py  generar_check_lemas.py  verificar_enunciados.py
pruebas/preguntas.yaml
lean/         proyecto Lake "Verificar" (ver LEEME.md)
tests/
docs/         reporte de entrega (md y pdf), reporte completo y evidencias
```

## Instalación (Python)

Se usa **Python 3.12** (ChromaDB todavía no es confiable en 3.14).

```powershell
py -3.12 -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Pon tu clave de [Google AI Studio](https://aistudio.google.com/apikey) en
`.env` como `GOOGLE_API_KEY=...`. El archivo `.env` no se sube.

## Corpus

Los apuntes de `data/teoria/` salen del libro abierto de W. Raji (CC BY),
en la traducción de LibreTexts Español. Ya están en el repo; para
regenerarlos:

```powershell
python scripts/descargar_raji.py
```

El script guarda el HTML en `.cache/raji/` (no se sube) y aplica un
glosario de correcciones a la traducción automática. Después hay que
revisar el texto a mano. Fuentes y licencias: `data/FUENTES.md`.

## Lean 4 + Mathlib

Solo hace falta para la pestaña **Demostrar** (`/prove`); el RAG funciona
sin Lean. Necesita unos 5 GB de disco y se hace una sola vez por máquina.

1. Instalar `elan` (el gestor de versiones de Lean), siguiendo
   <https://leanprover-community.github.io/get_started.html>.
2. Descargar Mathlib y compilar el proyecto de `lean/` (la versión de Lean
   está fijada en `lean/lean-toolchain`):

   ```powershell
   cd lean
   lake exe cache get
   lake build
   cd ..
   ```

   `lake exe cache get` descarga Mathlib ya compilada; sin ese paso la
   compilación tarda horas.

El paquete se llama `Verificar` y no `lean` porque ese nombre choca con la
biblioteca del propio Lean.

### Reglas del verificador (`app/tools/lean_check.py`)

- El enunciado lo fija el sistema; el LLM solo escribe las tácticas.
- Se rechazan `sorry`, `admit`, `axiom`, `native_decide`, `#eval`, `IO`,
  `unsafe`, `set_option`, `import`…
- `#print axioms` debe mostrar solo `propext`, `Classical.choice` y
  `Quot.sound`.
- Timeout configurable (`LEAN_TIMEOUT`, 120 s por defecto).

## Correr

En dos terminales, con el venv activado:

```powershell
uvicorn app.main:app --reload --port 8000
```

```powershell
streamlit run ui/streamlit_app.py
```

- API y documentación: <http://localhost:8000/docs>
- UI: <http://localhost:8501>

Primera vez: en la pestaña **Ingestar** pulsa "Indexar corpus" (o llama a
`POST /ingest`). Con la capa gratuita de Google AI tarda unos 3 minutos:
los embeddings se mandan en lotes de 20 y, si la cuota por minuto se agota,
la API espera y reintenta. Después pregunta en **Preguntar** (cada
respuesta tarda entre 15 y 40 s).

### Endpoints

| Método | Ruta | Qué hace |
|---|---|---|
| GET | `/health` | Estado de la API, la clave, Chroma y Lean |
| POST | `/ingest` | `{"corpus": "teoria"\|"lean"\|"todo", "reset": false}`: indexa `data/` |
| POST | `/ingest/files` | Sube `.md`, `.txt` o `.pdf` y los indexa en la teoría |
| GET | `/sources` | Archivos indexados y chunks por archivo |
| POST | `/query` | `{"question", "top_k"?, "source"?}` → `answer`, `citations`, `abstained`, `top_score` |
| POST | `/formalize` | `{"enunciado"}` → enunciado en Lean + propiedad para SymPy (para confirmarlo) |
| POST | `/prove` | `{"enunciado", "formalizacion"?, "max_intentos"?}` → `veredicto`, `prueba_lean`, `respuesta`, `traza`, `citations` |
| GET/POST | `/tools`, `/calc` | Herramientas de SymPy |

Prueba con `curl`:

```powershell
curl.exe -X POST http://localhost:8000/query -H "Content-Type: application/json" -d '{\"question\": \"¿Qué dice el teorema de Wilson?\"}'
```

### Chunking

Los apuntes se parten primero por sección (`## 3.05 …`) y luego en
ventanas de `CHUNK_WORDS` = 300 palabras con `CHUNK_OVERLAP` = 60 de
solape. Ningún chunk mezcla dos secciones, cada uno empieza con el título
de su sección y guarda en metadatos `source`, `section` y `url` (la página
original), lo que hace las citas precisas. La colección `teoria` tiene 90 chunks y
`lean_lemas` 73 (163 en total).
Reindexar un archivo borra antes sus chunks viejos.

## Pruebas

```powershell
python -m pytest -q
```

Las pruebas de la API usan embeddings y Gemini falsos: no gastan cuota ni
necesitan clave.

## Abstención

- `/query`, filtro 1: si el mejor score de Chroma (similitud coseno) es
  menor que `MIN_SCORE` (0.65 por defecto), se abstiene **sin llamar a
  Gemini**. Calibrado con `gemini-embedding-001` el 2026-11-30: las
  preguntas del tema dieron entre 0.726 y 0.792; las ajenas (mundial,
  capital de Francia, redes neuronales, curvas elípticas, recetas), entre
  0.522 y 0.599.
- `/query`, filtro 2: Gemini tiene la instrucción de responder
  `NO_EVIDENCIA` si los fragmentos no contestan la pregunta; en ese caso
  también se abstiene.
- En ambos casos `answer` = "No tengo evidencia suficiente…" y
  `abstained = true`.
- Para elegir `MIN_SCORE`: `python scripts/calibrar_umbral.py` muestra el
  mejor score de cada pregunta de `pruebas/preguntas.yaml`.
- `/prove`: si Lean no acepta la prueba en `max_intentos`, la respuesta es
  "no verificado". El agente nunca dice "demostrado" sin el OK de Lean.

## Agente (`/prove`)

Pestaña **Demostrar** de la UI, o `POST /formalize` y luego `POST /prove`.

1. **Formalizar** (`app/agent/formalize.py`): Gemini traduce el enunciado a
   Lean 4 y a una propiedad de Python sobre una variable. La UI muestra el
   enunciado en Lean para que la persona lo confirme o lo corrija. A partir
   de aquí el enunciado queda **fijo**: el agente solo escribe tácticas.
2. **Contraejemplos**: SymPy evalúa la propiedad en un rango (p. ej. 0…1000).
   Si falla para algún valor, el veredicto es **refutado** y no se llama a Lean.
3. **Bucle ReAct** (`app/agent/loop.py`, formato Thought / Action /
   Action Input / Observation). Herramientas:
   `buscar_teoria` (colección `teoria`), `buscar_lema` (colección
   `lean_lemas`), `calcular` (SymPy), `buscar_contraejemplo` y
   `verificar_lean` (`app/tools/lean_check.py`). Si Lean da un error, el
   agente lo lee como Observation y corrige, hasta `max_intentos`.
   Quién elige cada herramienta se explica en la sección siguiente.
4. **Veredicto**, decidido por el sistema y no por el modelo:
   `verificado` solo si Lean aceptó una prueba; `refutado` solo si SymPy
   encontró un contraejemplo; si no, `no_verificado` (y la respuesta lo
   advierte al principio, con el último error de Lean).

Cada intento con Lean tarda 7–15 s, así que `/prove` puede tardar unos
minutos. Necesita Lean instalado en el servidor (si no, responde 503).

## ¿Quién elige la herramienta?

Depende de la pestaña. No hay un clasificador ni una búsqueda de palabras
clave en el código: en la **Calculadora** elige la persona, en
**Demostrar** elige Gemini paso a paso, y en **Preguntar** no se usan
herramientas (siempre es el mismo camino del RAG).

| Pestaña / endpoint | Quién elige | Cómo se ejecuta |
|---|---|---|
| **Preguntar** (`/query`) | Nadie: el camino es fijo | Embedding → top-k en `teoria` → umbral → Gemini con citas |
| **Calculadora** (`/calc`) | La persona, en un menú | Streamlit pide la lista a `GET /tools`; `POST /calc {"tool", "args"}` llama a `calc.run(tool, args)` |
| **Demostrar** (`/prove`), paso 2 | El **sistema** (siempre) | Corre `buscar_contraejemplo` con la propiedad que dio la formalización, antes de que Gemini decida nada |
| **Demostrar** (`/prove`), bucle ReAct | **Gemini**, en cada vuelta | Escribe `Action: <nombre>`; Python ejecuta esa herramienta y le devuelve la `Observation` |

### Cómo decide Gemini en el bucle ReAct

1. **Qué ve.** El prompt del sistema (`app/agent/prompt.py`) lista las
   cinco herramientas con una descripción y el formato de su entrada. Esa
   lista sale del diccionario `TOOLS` de `app/agent/loop.py`. Debajo va el
   enunciado en Lean, ya fijo, y todo lo que pasó en las vueltas
   anteriores.
2. **Qué responde.** Una sola vuelta: `Thought` (qué piensa hacer),
   `Action` (el nombre de una herramienta) y `Action Input` (su entrada).
   La llamada usa `temperature=0` y se corta en `Observation:` para que el
   modelo no invente el resultado.
3. **Quién la ejecuta.** `parse.py` lee el nombre y la entrada.
   `_Agente.ejecutar` en `loop.py` busca ese nombre en una lista fija de
   casos (`if accion == "buscar_lema": …`). Si el nombre no existe o el
   JSON está mal, el error vuelve como `Observation` y el modelo corrige en
   la siguiente vuelta; la API no truena.
4. **Segundo nivel, en `calcular`.** El `Action Input` es un JSON
   `{"herramienta": …, "args": {…}}`. El campo `herramienta` elige una de
   las 14 funciones de SymPy registradas en `calc.TOOLS`, y `calc.run` la
   llama con esos argumentos. El modelo nunca ejecuta código propio.
5. **Quién decide el veredicto.** El sistema, no el modelo: "verificado"
   solo si `verificar_lean` devolvió OK, y "refutado" solo si
   `buscar_contraejemplo` encontró un caso.

### Ejemplo: una pregunta de divisibilidad

No existe una herramienta llamada "divisibilidad". La divisibilidad se
resuelve con piezas distintas según lo que se pida:

| Lo que pide la persona | Herramienta | Quién la elige |
|---|---|---|
| "¿Qué es el algoritmo de la división?" | Ninguna: RAG sobre `01_divisibilidad_euclides_induccion.md` | Camino fijo de `/query` |
| "¿mcd(252, 198) y su combinación lineal?" | `euclides_extendido` (o `mcd`) | La persona en la Calculadora, o Gemini con `calcular` |
| "¿Cuáles son los factores primos de 360?" | `factorizar` | La persona en la Calculadora, o Gemini con `calcular` |
| "Demuestra que 6 divide a n³ − n" | `buscar_contraejemplo` → `buscar_lema` → `verificar_lean` | El sistema el primer paso; Gemini los demás |

Recorrido de **"Para todo entero n, 6 divide a n³ − n"** en `/prove`:

1. **Formalizar** (Gemini, `formalize.py`). Devuelve el enunciado en Lean
   `∀ n : ℤ, 6 ∣ n ^ 3 - n` y la propiedad de Python
   `(n**3 - n) % 6 == 0`. Para la divisibilidad, el prompt le indica usar
   `∣` en Lean y `%` o `divide(d, n)` en la propiedad. La persona lo
   confirma.
2. **Contraejemplos** (lo hace el sistema, sin preguntarle a Gemini).
   Evalúa `(n**3 - n) % 6 == 0` para n = −500…500 con un evaluador seguro
   (`calc.buscar_contraejemplo`). No hay contraejemplo, así que sigue
   adelante.
3. **Bucle ReAct.** Traza ilustrativa (la redacta el modelo y varía en
   cada corrida; la real se ve en la UI y en `docs/evidencias/`):

   ```text
   Thought: Es divisibilidad con k pequeño; busco cómo pasar de ∣ a restos.
   Action: buscar_lema
   Action Input: divisibilidad y resto de la división
   Observation: [1] 07_mathlib_lemas.md — … `Nat.dvd_iff_mod_eq_zero` (score …) …
   Thought: En ℤ separo n según su resto módulo 6 y simplifico cada caso.
   Action: verificar_lean
   Action Input:
   intro n
   have h : n % 6 = 0 ∨ n % 6 = 1 ∨ n % 6 = 2 ∨ n % 6 = 3 ∨ n % 6 = 4 ∨ n % 6 = 5 := by omega
   rw [Int.dvd_iff_emod_eq_zero]
   rcases h with h | h | h | h | h | h <;> simp [pow_succ, Int.sub_emod, Int.mul_emod, h]
   Observation: VERIFICADO por Lean (axiomas: propext, Classical.choice, Quot.sound). Da la Final Answer.
   ```

   La prueba de esta traza compila con Lean tal como está escrita.

   El modelo eligió `buscar_lema` porque su descripción dice "busca lemas
   de Mathlib, tácticas y ejemplos de Lean", y `verificar_lean` porque el
   prompt exige que solo Lean decide si una prueba es correcta.
4. **Veredicto.** Como Lean aceptó, el sistema marca **verificado**. La UI
   muestra la prueba exacta, la traza de Thought / Action / Observation y
   las citas de los lemas usados.

## Documentación y evidencias

- [`docs/REPORTE_ENTREGA.md`](docs/REPORTE_ENTREGA.md) y su
  [PDF](docs/REPORTE_ENTREGA.pdf): el reporte de una página que pide el
  proyecto, con un anexo de evidencias.
- [`docs/REPORTE.md`](docs/REPORTE.md): el reporte completo, con
  diagramas, resultados y decisiones técnicas.
- `docs/evidencias/`: capturas de `/docs`, Streamlit con citas, la misma
  pregunta con `curl`, la abstención, la persistencia tras reiniciar y
  `/prove`. `docs/videoRAG.mp4`: video de la demo.
- `data/FUENTES.md`: fuentes y licencias del corpus.
