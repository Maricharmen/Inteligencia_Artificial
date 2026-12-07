# Reporte — Agente RAG de teoría de números

Versión en PDF (una página más anexo de evidencias): [`REPORTE_ENTREGA.pdf`](REPORTE_ENTREGA.pdf).

## 1. Dominio y tamaño del corpus

Teoría de números elemental: divisibilidad, primos, congruencias, Fermat, Euler, Wilson, teorema
chino del resto, funciones aritméticas, raíces primitivas y residuos cuadráticos. 8 documentos en
Markdown (~26 800 palabras, 163 chunks) en dos colecciones de ChromaDB.
**`teoria`:** 5 capítulos (~20 800 palabras, 90 chunks) de *Teoría de números elementales* de
W. Raji, LibreTexts Español (CC BY), con la traducción revisada. **`lean_lemas`:** 3 apuntes del
equipo (~6 000 palabras, 73 chunks) con tácticas de Lean, 51 lemas de Mathlib (Apache 2.0) y
21 ejemplos. **Modelo de embedding:** `gemini-embedding-001` (Google AI, 3 072 dimensiones).

## 2. Partición: tamaño, overlap y por qué

Primero se corta por sección (cada encabezado `##` del Markdown) y luego en ventanas de
**300 palabras con 60 de solape** (20 %), configurables con `CHUNK_WORDS` y `CHUNK_OVERLAP`.
**Por qué:** 300 palabras alcanzan para un teorema con su demostración, y un chunk más largo
mezcla temas y diluye el vector; cortar por sección evita que un chunk junte dos temas; el solape
hace que una demostración partida por un corte aparezca completa en uno de los dos chunks. Cada
chunk empieza con el título de su sección y guarda en metadatos `source`, `title`, `section`, su
índice y la URL original, para citar con precisión. En los apuntes de Lean hay además un chunk
por lema, para recuperar el lema exacto y no un bloque con siete.

## 3. Cómo decide abstenerse

**Filtro 1 (score).** Si el mejor score de Chroma (similitud coseno) es menor que **0.65**, se
abstiene sin llamar a Gemini. El umbral se calibró con preguntas reales: las del tema dieron
0.726 a 0.792 y las ajenas (mundial, recetas, curvas elípticas) 0.522 a 0.599.

**Filtro 2 (modelo).** Gemini recibe los chunks numerados `[1]…[k]` con la instrucción de
responder solo con ellos, en español y citando; si no cubren la pregunta responde `NO_EVIDENCIA`.
Ejemplo: "¿Qué dice la hipótesis de Riemann?" pasó el filtro 1 (0.662) y Gemini se abstuvo. En
ambos casos `answer` dice "No tengo evidencia suficiente…", `abstained = true` y la API responde
200, no 500.

## 4. Qué sale de Google AI y qué hace ChromaDB

Google AI aporta dos modelos distintos. **Embeddings:** `gemini-embedding-001` convierte en
vector cada chunk (`RETRIEVAL_DOCUMENT`) y cada pregunta (`RETRIEVAL_QUERY`), siempre con el
mismo modelo. **Generación:** Gemini (`gemini-3.6-flash`) redacta la respuesta en español con
citas `[n]` usando solo los chunks recuperados. **ChromaDB** guarda en disco (`chroma/`) los
vectores que ya calculó Google AI (se le pasan con `embeddings=`; no usa su embedder propio), el
texto y los metadatos, y devuelve los top-k vecinos por coseno (k = 4 por defecto, configurable),
con filtro opcional por archivo. Reiniciar la API no borra el índice. Streamlit solo habla con
FastAPI (`/health`, `/ingest`, `/query`, `/formalize`, `/prove`, `/calc`).

## Extensión: agente con verificación en Lean

Un modelo de lenguaje puede escribir una demostración convincente y falsa, así que `/prove` no
confía en él: Gemini traduce el enunciado a Lean 4 (la persona lo confirma), SymPy busca
contraejemplos y un bucle ReAct busca lemas en `lean_lemas`, escribe la prueba y la compila con
Lean 4 + Mathlib hasta que pase. En cada vuelta Gemini elige la herramienta por nombre
(`Action: buscar_lema`, `calcular`, `verificar_lean`…) y Python la ejecuta; la prueba con números la
corre siempre el sistema. Solo es "verificado" si Lean la acepta; se rechazan `sorry`,
`axiom` y `native_decide`.

| Enunciado | Veredicto |
|---|---|
| Todo impar mayor que 1 es primo | Refutado en 3 s: contraejemplo $n = 9$, sin Lean |
| Para todo entero $n$, $3 \mid n^3 - n$ | Verificado por Lean en el primer intento |
| Para todo entero $n$, $6 \mid n^3 - n$ | Verificado por Lean en el primer intento |
| Wilson para $p = 7$: $7 \mid 6! + 1$ | Verificado por Lean en el primer intento |

Evidencias en `docs/evidencias/`: Streamlit con citas y scores, la misma pregunta con `curl`,
abstención fuera de dominio, persistencia tras reiniciar y `/prove`.
