# Agente de teoría de números — reporte del proyecto

> Explica qué hace, cómo funciona por dentro, qué datos usa y qué
> resultados obtiene.

---

## 1. En 30 segundos

Construimos un **asistente de teoría de números** (divisibilidad, primos,
congruencias, Fermat, Euler, Wilson, residuos cuadráticos…) que:

1. **Responde preguntas** usando *solo* un conjunto de apuntes que le dimos,
   y **cita** de qué parte de los apuntes sacó cada afirmación.
2. **Se niega a responder** cuando la pregunta no está en los apuntes, en
   vez de inventar.
3. **Hace cálculos exactos** (inversos modulares, factorizaciones, teorema
   chino del resto…) con una librería de matemáticas, no "de memoria".
4. **Intenta demostrar enunciados** y le pide a un
   programa verificador, **Lean**, que confirme que la demostración es
   correcta. Si Lean no la acepta, el sistema no dice "demostrado".

La idea de fondo es simple: **un modelo de lenguaje puede sonar seguro y
estar equivocado**. Por eso cada respuesta tiene un respaldo: una cita a
los apuntes, un cálculo hecho por una librería o una verificación formal.

---

## 2. El problema que resuelve

Los modelos de lenguaje (como ChatGPT o Gemini) generan texto prediciendo
qué palabra sigue. Eso los hace muy buenos para explicar, pero tienen tres
debilidades graves en matemáticas:

| Debilidad | Ejemplo | Cómo la atacamos |
|---|---|---|
| **Inventan datos** ("alucinan") | Citan un teorema que no existe | Solo responden con fragmentos de los apuntes y los citan `[1]`, `[2]` |
| **Se equivocan en cuentas** | Dicen que 3¹⁰⁰ mod 7 = 2 (es 4) | Las cuentas las hace SymPy, una librería de cálculo exacto |
| **Escriben demostraciones que parecen correctas pero no lo son** | Un paso que no se sigue del anterior | Lean revisa cada paso con lógica formal; si algo falla, lo rechaza |

---

## 3. Conceptos básicos (sin tecnicismos)

**RAG (Retrieval-Augmented Generation, "generación aumentada con
búsqueda").** En vez de preguntarle al modelo "de memoria", primero
**buscamos** en nuestros apuntes los párrafos relevantes y se los damos
junto con la pregunta: *"responde usando solo esto"*. Es como un examen a
libro abierto, pero con la regla de citar la página.

**Chunk (fragmento).** Los apuntes son largos, así que los partimos en
pedazos de unas 300 palabras. Cada pedazo es un *chunk*. Lo que se busca y
se cita son chunks.

**Embedding (vector).** Una lista de números (3 072 en nuestro caso) que
representa el *significado* de un texto. Textos con significado parecido
tienen vectores parecidos, aunque usen palabras distintas. Así, "¿qué dice
el pequeño teorema de Fermat?" encuentra el párrafo correcto aunque no
coincidan las palabras exactas.

**Base de datos vectorial.** Un almacén que guarda los vectores de todos
los chunks y, dada una pregunta, devuelve los más parecidos. Usamos
**ChromaDB**.

**Score (similitud).** Un número de 0 a 1 que dice qué tan parecido es un
chunk a la pregunta. Lo usamos para decidir si hay evidencia suficiente.

**Agente.** Un programa que usa un modelo de lenguaje para **decidir qué
hacer**, paso a paso: buscar en los apuntes, hacer una cuenta, intentar una
demostración, leer el error y reintentar… El RAG simple siempre hace lo
mismo (buscar y responder); el agente elige sus herramientas.

**Lean.** Un lenguaje de programación y verificador de demostraciones
matemáticas. Si una demostración escrita en Lean "compila", es correcta
con certeza lógica. **Mathlib** es su biblioteca de matemáticas: miles de
teoremas ya demostrados que podemos usar.

**SymPy.** Una librería de Python para matemáticas exactas. La usamos para
todas las cuentas.

---

## 4. Cómo funciona

### 4.1 Vista general

```mermaid
flowchart LR
    U[Persona] --> UI[Interfaz web<br/>Streamlit]
    UI -->|HTTP| API[API<br/>FastAPI]
    API --> G1[Google AI<br/>embeddings]
    API --> DB[(ChromaDB<br/>apuntes en vectores)]
    API --> G2[Gemini<br/>redacta la respuesta]
    API --> S[SymPy<br/>cálculos]
    API --> L[Lean + Mathlib<br/>verifica demostraciones]
```

- La **interfaz** (página web) nunca habla directamente con la base de
  datos ni con Google: todo pasa por la **API**. Así cualquier otra
  aplicación podría usar el mismo sistema.
- Google AI se usa para dos cosas distintas: convertir texto en vectores
  (**embeddings**) y redactar respuestas (**Gemini**).

### 4.2 Preparación: cargar los apuntes (una sola vez)

```mermaid
flowchart LR
    A[Apuntes .md] --> B[Partir en chunks<br/>por sección, 300 palabras]
    B --> C[Google AI convierte<br/>cada chunk en vector]
    C --> D[(ChromaDB guarda<br/>vector + texto + origen)]
```

Cada chunk se guarda con su **origen**: archivo, sección (por ejemplo
"3.05 Teoremas de Fermat, Euler y Wilson") y enlace a la página original.
Eso es lo que permite citar con precisión.

### 4.3 Qué pasa cuando alguien pregunta

Ejemplo real: **"¿Qué dice el teorema de Wilson?"**

```mermaid
flowchart TD
    Q[Pregunta] --> E[1. Convertir la pregunta en vector]
    E --> R[2. Buscar los 4 chunks más parecidos]
    R --> F{3. ¿El mejor score<br/>llega a 0.65?}
    F -- No --> X[Se abstiene:<br/>'No tengo evidencia suficiente']
    F -- Sí --> G[4. Gemini redacta usando SOLO esos chunks<br/>y cita cada afirmación]
    G --> H{5. ¿Gemini dice que<br/>los chunks no alcanzan?}
    H -- Sí --> X
    H -- No --> OK[Respuesta con citas y fragmentos visibles]
```

Resultado real del sistema:

> El **Teorema de Wilson** establece que si $p$ es un número primo,
> entonces $p$ divide a $(p-1)!+1$ [1]. De forma equivalente,
> $(p-1)! \equiv -1 \pmod{p}$ [1][2]. Asimismo, el recíproco también se
> cumple: si $(m-1)!+1 \equiv 0 \pmod m$ con $m \ge 2$, entonces $m$ es
> primo [2].
>
> [1] score 0.769 — `03_congruencias_fermat_euler_tcr.md`, sección 3.05
> [2] score 0.760 — misma sección

La interfaz muestra la respuesta con las fórmulas bien dibujadas y, debajo,
cada fragmento citado para que la persona pueda comprobarlo.

### 4.4 Qué pasa cuando alguien pide una demostración

Ejemplo: **"Demuestra que para todo entero n, 6 divide a n³ − n"**.

```mermaid
flowchart TD
    P[Enunciado en español] --> F1[1. Traducirlo a Lean<br/>y mostrarlo para confirmar]
    F1 --> F2[2. Probar con números del 0 al 1000<br/>con SymPy: ¿hay contraejemplo?]
    F2 -- Sí hay --> NO[Es falso: mostrar el contraejemplo]
    F2 -- No hay --> F3[3. Buscar lemas útiles de Mathlib<br/>en los apuntes de Lean]
    F3 --> F4[4. Escribir la demostración]
    F4 --> F5{5. ¿Lean la acepta?}
    F5 -- Sí --> SI[✅ Verificado por Lean]
    F5 -- No --> F6[Leer el error de Lean,<br/>buscar otros lemas, reintentar]
    F6 -->|máx. 5 intentos| F4
    F6 -->|se acabaron los intentos| NV[❌ No verificado + último error]
```

La regla de oro: **el sistema nunca dice "demostrado" si Lean no lo
aceptó**. El veredicto lo decide el sistema, no el modelo: "verificado"
solo si Lean aceptó una prueba y "refutado" solo si SymPy encontró un
contraejemplo. Tampoco se acepta que el agente se rinda mientras le queden
intentos.

Resultados reales (Gemini + Lean, 2026-12-06):

| Enunciado | Veredicto |
|---|---|
| Todo número impar mayor que 1 es primo | ❌ Falso: contraejemplo $n = 9$, en 3 s y sin llamar a Lean |
| Para todo entero $n$, $3 \mid n^3 - n$ | ✅ Verificado por Lean en el primer intento |
| Para todo entero $n$, $6 \mid n^3 - n$ | ✅ Verificado por Lean en el primer intento |
| Wilson para $p = 7$: $7 \mid 6! + 1$ | ✅ Verificado por Lean (`decide`) |

Cada demostración tarda entre 1 y 3 minutos.

### 4.5 ¿Quién elige qué herramienta usar?

El sistema tiene herramientas (buscar en los apuntes, buscar lemas,
calcular con SymPy, probar con números, verificar con Lean), pero **no
todas las elige la misma pieza**:

| Dónde | Quién elige | Cómo |
|---|---|---|
| Pestaña **Preguntar** | Nadie: siempre el mismo camino | Buscar en los apuntes → filtro 0.65 → Gemini con citas |
| Pestaña **Calculadora** | **La persona** | Escoge la herramienta en un menú y escribe los números |
| **Demostrar**, prueba con números | **El sistema**, siempre y primero | Antes de que el modelo haga nada |
| **Demostrar**, el resto | **Gemini**, paso a paso | Escribe el nombre de la herramienta; Python la ejecuta |

En **Demostrar**, Gemini recibe en sus instrucciones la lista de
herramientas con una frase que dice para qué sirve cada una. En cada
vuelta responde con tres líneas:

```text
Thought: lo que piensa hacer
Action: el nombre de una herramienta (por ejemplo buscar_lema)
Action Input: lo que le pasa a esa herramienta
```

El programa lee el nombre, ejecuta **esa** herramienta y le devuelve el
resultado como `Observation`. Gemini lo lee y decide la siguiente acción.
Si escribe un nombre que no existe, recibe el error como `Observation` y
lo corrige. Gemini nunca ejecuta código por su cuenta: solo puede escoger
entre las herramientas de la lista, y para `calcular` escoge además una
de las 14 funciones de SymPy por nombre (por ejemplo
`{"herramienta": "mcd", "args": {"a": 252, "b": 198}}`).

**Ejemplo con divisibilidad.** No hay una herramienta llamada
"divisibilidad"; según la pregunta se usa una pieza distinta:

| Lo que se pide | Qué se usa | Quién lo elige |
|---|---|---|
| "¿Qué es el algoritmo de la división?" | Búsqueda en los apuntes del capítulo 1 | Camino fijo de Preguntar |
| "mcd de 252 y 198 como combinación lineal" | `euclides_extendido` | La persona (Calculadora) o Gemini (`calcular`) |
| "Demuestra que 6 divide a n³ − n" | Prueba con números → `buscar_lema` → `verificar_lean` | El sistema la primera; Gemini las demás |

En el último caso, la traducción a Lean da `∀ n : ℤ, 6 ∣ n ^ 3 - n` y la
propiedad `(n**3 - n) % 6 == 0`. El sistema la prueba de −500 a 500 sin
encontrar contraejemplo. Después Gemini busca lemas de divisibilidad,
escribe una prueba por casos según el resto de n entre 6 y la manda a
`verificar_lean`. Como Lean la acepta, el veredicto es **verificado**.

---

## 5. Las piezas del sistema

| Pieza | Tecnología | Para qué sirve | Por qué esa |
|---|---|---|---|
| Interfaz | **Streamlit** | Página web: preguntar, cargar documentos, calculadora | Exigida por el proyecto; se programa en Python |
| API | **FastAPI** | El "mostrador" por donde pasa todo; documentación automática en `/docs` | Exigida por el proyecto |
| Base vectorial | **ChromaDB** | Guarda los chunks y encuentra los más parecidos | Exigida; persiste en disco |
| Embeddings | **Google AI** `gemini-embedding-001` | Texto → vector de 3 072 números | Exigida; mismo modelo para apuntes y preguntas |
| Redacción | **Gemini** `gemini-3.6-flash` | Escribe la respuesta en español con citas | Mismo proveedor |
| Cálculo | **SymPy** | 14 herramientas exactas (ver abajo) | Precisión garantizada |
| Verificación | **Lean 4 + Mathlib** v4.37.0-rc2 | Juez de las demostraciones | Verificación formal, estándar en investigación |
| Lenguaje | **Python 3.12** | Todo el sistema, salvo las demostraciones | Exigido por las librerías; 3.14 aún da problemas con ChromaDB |

**Herramientas de cálculo (SymPy):** factorizar, ¿es primo?, mcd, mcm,
algoritmo de Euclides extendido (con pasos), inverso modular, potencia
modular, φ de Euler, orden multiplicativo, raíz primitiva, resolver
congruencias lineales, teorema chino del resto, símbolo de Legendre y
búsqueda de contraejemplos.

---

## 6. Los datos (el corpus)

### Apuntes de teoría — lo que usa `/query`

| | |
|---|---|
| Fuente | Libro abierto *Teoría de números elementales*, de **Wissam Raji**, traducido por **LibreTexts Español** |
| Licencia | **CC BY** (se puede copiar y adaptar dando crédito) |
| Contenido | Capítulos 1–5: divisibilidad e inducción, primos, congruencias (Fermat, Euler, Wilson, TCR), funciones aritméticas, raíces primitivas y residuos cuadráticos |
| Tamaño | 5 archivos, ~20 800 palabras, **90 chunks** |
| Cómo se obtuvo | Script `scripts/descargar_raji.py`: descarga las páginas, conserva las fórmulas en LaTeX y corrige errores comunes de la traducción automática |

¿Por qué no un libro en PDF? Porque (1) casi todos tienen derechos de
autor y el corpus va dentro del repositorio, (2) al extraer texto de un PDF
las fórmulas salen rotas y (3) buscábamos material en español.

### Apuntes de Lean — lo que usa el agente

| Archivo | Qué contiene | Chunks |
|---|---|---|
| `06_lean_tacticas.md` | Las "tácticas" de Lean útiles en teoría de números (`decide`, `omega`, `ring`, `simp`…) | 7 |
| `07_mathlib_lemas.md` | 51 lemas de Mathlib con su enunciado y explicación en español | 7 de sección + 51, uno por lema |
| `08_ejemplos_lean.md` | 21 demostraciones de ejemplo que compilan | 8 |

Total: ~6 000 palabras, 73 chunks. Escritos por el equipo; los enunciados
de los lemas vienen de Mathlib (Apache 2.0). Los 51 nombres de lemas y los
21 ejemplos se comprueban automáticamente con `lake build`.

Todas las fuentes y licencias están en `data/FUENTES.md`.

---

## 7. Cómo decide no responder

Hay **dos filtros**, uno antes y otro después de llamar a Gemini:

1. **Filtro de similitud.** Si el chunk más parecido tiene un score menor
   que **0.65**, se abstiene sin llamar a Gemini (más rápido y más barato).
2. **Filtro del modelo.** Gemini tiene la instrucción de responder la
   palabra clave `NO_EVIDENCIA` si los fragmentos no tratan el tema. Si lo
   hace, el sistema también se abstiene.

El umbral 0.65 no es arbitrario: lo **calibramos** con preguntas reales.

| Tipo de pregunta | Mejor score obtenido |
|---|---|
| Del tema (Fermat, Euclides, congruencias, Möbius, diofantinas…) | **0.726 – 0.792** |
| Ajenas (mundial de fútbol, capital de Francia, redes neuronales, receta de pastel) | **0.522 – 0.587** |
| Tema cercano que no está en los apuntes (curvas elípticas) | 0.599 |

El 0.65 queda en medio, con margen hacia los dos lados.

**¿Por qué hacen falta los dos filtros?** Caso real: *"¿Qué dice la
hipótesis de Riemann?"* obtuvo score 0.662 (pasa el filtro 1, porque los
apuntes hablan de conjeturas sobre primos), pero Gemini notó que ningún
fragmento menciona a Riemann y se abstuvo (filtro 2).

---

## 8. Cómo evitamos que el verificador sea engañado

Lean tiene "atajos" que hacen que una demostración incompleta compile.
Un modelo de lenguaje podría usarlos sin querer (o "a propósito" para
cumplir la tarea). El verificador (`app/tools/lean_check.py`) los bloquea:

| Trampa posible | Defensa |
|---|---|
| Escribir `sorry` o `admit` ("lo demuestro después") | Se rechaza el texto antes de llamar a Lean |
| Declarar un `axiom` (asumir lo que se quiere probar) | Igual: rechazado |
| `native_decide` (confiar en código compilado sin revisar) | Rechazado |
| Cambiar el enunciado por uno más fácil | El enunciado lo escribe el sistema; el modelo solo escribe los pasos |
| Ejecutar código arbitrario (`#eval`, `IO`, …) | Rechazado |
| Colar un axioma raro por otro camino | Al final se revisa con `#print axioms` que solo use los 3 axiomas estándar de Lean |
| Quedarse colgado | Tiempo máximo de 120 s por intento |

Probado con Lean real:

| Caso | Resultado |
|---|---|
| `n + 0 = n` bien demostrado | ✅ aceptado |
| `4! = 24` | ✅ aceptado |
| Wilson para p = 7: `6! ≡ −1 (mod 7)` | ✅ aceptado |
| `3⁶ ≡ 1 (mod 7)` (Fermat) | ✅ aceptado |
| Demostración con `sorry` | 🚫 rechazada sin llamar a Lean |
| `n + 1 = n` (falso) | 🚫 rechazada, con el error de Lean |

Cada verificación tarda entre 7 y 15 segundos (unos 30 la primera vez).

---

## 9. Resultados

### Preguntas al RAG (con Google AI real)

| Pregunta | Resultado |
|---|---|
| ¿Qué dice el pequeño teorema de Fermat? | ✅ Responde, cita la sección 3.05 |
| ¿Cómo funciona el algoritmo de Euclides extendido? | ✅ Responde (aclara que los apuntes lo describen sin usar ese nombre) |
| ¿Cuándo tiene solución $ax \equiv b \pmod m$? | ✅ Responde, cita la sección 3.03 |
| ¿Qué dice el teorema de Wilson? / ¿Conjetura de Goldbach? | ✅ Responden |
| ¿Qué dice el teorema chino del resto? (desde la interfaz) | ✅ Responde con fórmulas y 4 fragmentos |
| ¿Quién ganó el mundial 2022? | 🚫 Se abstiene (filtro 1) |
| ¿Qué es una curva elíptica? | 🚫 Se abstiene (filtro 1) |
| ¿Qué dice la hipótesis de Riemann? | 🚫 Se abstiene (filtro 2) |

Tiempos: cargar los apuntes tarda ~3 minutos (límite de la cuota gratuita
de Google); cada respuesta tarda entre 15 y 40 segundos.

### Pruebas automáticas

**44 pruebas** que se corren con `python -m pytest -q`. Cubren las
herramientas de cálculo, la partición en chunks, el verificador (con y sin
Lean real), el agente y la API completa. Las pruebas de la API usan versiones falsas de
Google para no gastar cuota.

---

## 10. Mapa del repositorio

```
agente-teoria-numeros/
├── app/                  ← el sistema (API)
│   ├── main.py             puertas de entrada: /health, /ingest, /query, /formalize, /prove, /calc
│   ├── config.py           ajustes (modelo, umbral 0.65, tamaño de chunk…)
│   ├── rag/                búsqueda y respuesta
│   │   ├── chunk.py          parte los apuntes en chunks
│   │   ├── embed.py          texto → vector (Google AI)
│   │   ├── store.py          guarda y busca en ChromaDB
│   │   ├── ingest.py         carga de documentos
│   │   └── generate.py       redacta con Gemini y decide abstenerse
│   ├── tools/              herramientas del agente
│   │   ├── calc.py           14 cálculos con SymPy
│   │   └── lean_check.py     verificador de Lean con sus defensas
│   └── agent/              el agente: formalizar, ReAct, veredicto
├── ui/streamlit_app.py   ← la página web
├── data/
│   ├── teoria/             5 apuntes de teoría (Raji, CC BY)
│   ├── lean/               3 apuntes de Lean
│   └── FUENTES.md          origen y licencia de cada archivo
├── lean/                 ← proyecto de Lean (Mathlib se descarga aparte, ~5 GB)
│   └── Verificar/          Ejemplos.lean (21 ejemplos), Lemas.lean (51 #check)
├── scripts/              ← utilidades: descargar apuntes, calibrar umbral, revisar lemas del 07
├── pruebas/preguntas.yaml← preguntas de prueba para la entrega
├── tests/                ← 44 pruebas automáticas
├── README.md             ← cómo instalar y correr
└── docs/                 ← este reporte, el de una página (md y pdf) y evidencias/
```

---

## 11. Decisiones técnicas

| Decisión | Por qué |
|---|---|
| Embeddings en lotes de 20, con espera y reintento | La capa gratuita de Google limita los tokens por minuto |
| Umbral de abstención 0.65 | Calibrado con preguntas reales (ver sección 7); queda entre las del tema y las ajenas |
| Instrucciones a Gemini que aceptan sinónimos y respuestas parciales | Así responde aunque la pregunta no use las palabras exactas de los apuntes, y aclara qué falta |
| Importar solo los módulos de Mathlib de teoría de números | `import Mathlib` carga ~5.5 GB por archivo; con 8 GB de RAM no compila |
| `open scoped Nat` en cada verificación | Activa la notación `n !` del factorial |
| `Lemas.lean` y `scripts/verificar_enunciados.py` | Comprueban contra Mathlib que los 51 nombres y las firmas del apunte 07 existen y son correctos |
| Saltos de línea LF (`.gitattributes`) y normalización al leer | El chunking de los bloques de Lean depende de ellos |
| El sistema no acepta la respuesta final del agente mientras queden intentos | Evita que el modelo se rinda antes de tiempo |
| Tiempo límite de 150 s (Gemini) y 60 s (embeddings), con modelo de respaldo | Ninguna pregunta se queda esperando indefinidamente |
| Glosario de correcciones en `scripts/descargar_raji.py` | Corrige frases de la traducción automática ("Dejar m ser…" → "Sea m…") |

---

## 12. Cómo probarlo

Instrucciones completas en el [`README.md`](../README.md). En resumen:

1. Python 3.12, crear el entorno e instalar `requirements.txt`.
2. Poner una clave gratuita de [Google AI Studio](https://aistudio.google.com/apikey) en `.env`.
3. Levantar la API (`uvicorn app.main:app --port 8000`) y la interfaz
   (`streamlit run ui/streamlit_app.py`).
4. En la pestaña **Ingestar**, pulsar "Indexar corpus" (una vez).
5. Preguntar en la pestaña **Preguntar**.

Lean es opcional para el RAG; hace falta para la parte de demostraciones
(ver `lean/LEEME.md`).

---

## 13. Glosario rápido

| Término | Significado |
|---|---|
| **Abstenerse** | Responder "no tengo evidencia suficiente" en lugar de inventar |
| **API** | Programa que recibe peticiones y devuelve respuestas; aquí, el centro del sistema |
| **Axioma** | Algo que se asume sin demostrar; Lean solo permite 3 estándar |
| **Chunk** | Fragmento de unas 300 palabras de los apuntes |
| **Cita `[n]`** | Número que indica de qué fragmento sale una afirmación |
| **Corpus** | El conjunto de documentos que el sistema puede consultar |
| **Embedding** | Lista de números que representa el significado de un texto |
| **Gemini** | Modelo de lenguaje de Google que redacta las respuestas |
| **Herramienta** | Función que el agente puede pedir: buscar, calcular, probar con números o verificar con Lean |
| **Lean** | Verificador formal de demostraciones |
| **Lema** | Teorema pequeño que se usa para demostrar otros |
| **Mathlib** | Biblioteca de matemáticas de Lean (miles de teoremas ya demostrados) |
| **RAG** | Buscar primero en documentos y luego generar la respuesta con ellos |
| **ReAct** | Formato del agente: piensa (Thought), elige una herramienta (Action), lee el resultado (Observation) y repite |
| **Score** | Qué tan parecido es un fragmento a la pregunta (0 a 1) |
| **SymPy** | Librería de Python para cálculos matemáticos exactos |
| **Táctica** | Instrucción de Lean para avanzar en una demostración |
| **Umbral** | Score mínimo (0.65) para considerar que hay evidencia |
