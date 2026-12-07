# Agente de teoría de números

Proyecto final de RAG: un **agente** que responde preguntas de teoría de
números con evidencia de un corpus, hace los cálculos con **SymPy** y
verifica demostraciones con **Lean 4 + Mathlib**.

| Capa | Tecnología | Rol |
|---|---|---|
| UI | Streamlit | Cargar documentos, preguntar, demostrar, calculadora |
| API | FastAPI | `/health`, `/ingest`, `/query`, `/formalize`, `/prove`, `/calc`, `/tools` |
| Índice | ChromaDB (persistente) | Colecciones `teoria` y `lean_lemas` |
| Embeddings | Google AI (`gemini-embedding-001`) | Mismo modelo para chunks y preguntas |
| Generación | Gemini | Respuestas en español con citas `[n]` |
| Cálculo | SymPy | Todos los números que reporta el agente |
| Verificación | Lean 4 + Mathlib | Juez de las demostraciones |

```
Streamlit (8501) ── HTTP ──> FastAPI (8000)
                               ├── Google AI → embeddings y Gemini
                               ├── ChromaDB  → k-NN sobre teoria / lean_lemas
                               ├── SymPy     → herramientas de cálculo
                               └── Lean 4    → lake env lean (subproceso)
```

## Estado

| Fase | Contenido | Estado |
|---|---|---|
| 0 | Esqueleto, herramientas SymPy, verificador de Lean, pruebas | ✅ |
| 1 | Corpus de teoría, `/ingest`, `/query` con citas y abstención, UI | ✅ probado con Google AI; traducción revisada |
| 2 | Proyecto de Lean con Mathlib y corpus de Lean | ✅ `lake build`, verificador con Lean real, 73 chunks de Lean indexados |
| 3 | Agente ReAct en `/prove` con traza en la UI | ✅ probado con Gemini y Lean reales |
| 4 | Evidencias y reporte | ⏳ pendiente |

👉 **La lista detallada de tareas, con casillas y responsables, está en
[PENDIENTES.md](PENDIENTES.md).**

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
PENDIENTES.md lista de tareas del equipo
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

Necesita unos 5 GB de disco. Se hace una sola vez por máquina.

1. Instalar `elan` (el gestor de versiones de Lean), siguiendo
   <https://leanprover-community.github.io/get_started.html>.
2. Crear el proyecto dentro de `lean/` **después** de que exista el repo de
   git (si no, Lake crea un repo de git anidado dentro de `lean/`):

   ```powershell
   cd lean
   lake +leanprover-community/mathlib4:lean-toolchain init Verificar math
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
original), lo que hace las citas precisas. El corpus actual da 90 chunks.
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
3. **Bucle ReAct** (`app/agent/loop.py`, mismo formato Thought / Action /
   Observation que `Agentic programming/project/react`). Herramientas:
   `buscar_teoria` (colección `teoria`), `buscar_lema` (colección
   `lean_lemas`), `calcular` (SymPy), `buscar_contraejemplo` y
   `verificar_lean` (`app/tools/lean_check.py`). Si Lean da un error, el
   agente lo lee como Observation y corrige, hasta `max_intentos`.
4. **Veredicto**, decidido por el sistema y no por el modelo:
   `verificado` solo si Lean aceptó una prueba; `refutado` solo si SymPy
   encontró un contraejemplo; si no, `no_verificado` (y la respuesta lo
   advierte al principio, con el último error de Lean).

Cada intento con Lean tarda 7–15 s, así que `/prove` puede tardar unos
minutos. Necesita Lean instalado en el servidor (si no, responde 503).
