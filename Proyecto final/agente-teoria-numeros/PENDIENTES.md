# Pendientes del proyecto

Lista de trabajo del equipo. Marquen `[x]` al terminar y pongan su nombre
en **Quién** al tomar una tarea, para no duplicar trabajo.
Última actualización: 2026-12-06.

## Resumen

| Fase | Qué | Estado |
|---|---|---|
| 0 | Esqueleto, herramientas SymPy, verificador de Lean (sin Lean real), pruebas | ✅ |
| 1 | Corpus de teoría, `/ingest`, `/query`, UI Preguntar/Ingestar | ✅ |
| 2 | Lean + Mathlib instalados, corpus de Lean, verificador probado con Lean real | ✅ |
| 3 | Agente ReAct en `/prove` y pestaña Demostrar | ✅ (falta la evaluación con miniF2F, opcional) |
| 4 | Evidencias, reporte y README final | ✅ (falta confirmar el formato de entrega con el profesor) |

---

## Fase 1 — Cerrar el RAG

| ✔ | Tarea | Quién |
|---|---|---|
| [x] | Revisar a mano la traducción automática de los 5 archivos de `data/teoria/` (ver errores típicos abajo) | |
| [x] | Después de corregir, volver a indexar (`POST /ingest` con `reset: true`) y repetir `python scripts/calibrar_umbral.py` | |
| [x] | (Opcional) Borrar `data/teoria/.gitkeep`, ya no hace falta | |

Errores típicos de la traducción que conviene buscar:

- "Dejar $a, b$ … denotar enteros" → "Sean $a, b$ … enteros" (quedan unos 16 "Dejar").
- "Ahora vamos $p>2$" → "Ahora sea $p>2$".
- "$m$ es primordial" → "$m$ es primo".
- Restos en inglés: "Express 29 como…", "Mobius" → "Möbius".
- Títulos con mayúsculas raras: "Raíces Primitivas para primos".

> ⚠️ Si corrigen a mano, **no vuelvan a correr** `scripts/descargar_raji.py`:
> sobrescribe los archivos. Si prefieren correcciones automáticas, agréguenlas
> al `GLOSARIO` del script y regeneren.

---

## Fase 2 — Lean + Mathlib

### Instalación (una vez por máquina, ~5 GB)

| ✔ | Tarea | Quién |
|---|---|---|
| [x] | Instalar `elan`: <https://leanprover-community.github.io/get_started.html> | Hectorzz626 |
| [x] | En `lean/`: `lake +leanprover-community/mathlib4:lean-toolchain init Verificar math` (2026-12-04, Lean y Mathlib v4.37.0-rc2) | Hectorzz626 |
| [x] | `lake exe cache get` y **`lake build`** completo (2026-12-06: 5 949 pasos, ~3 min). `Verificar.lean` importa `Ejemplos` y `Lemas`, así que revisa los 21 ejemplos **y** los 51 nombres del apunte 07 | Maricharmen |
| [x] | Cambiar `import Mathlib` por módulos concretos en `Ejemplos.lean`, `Lemas.lean` y el verificador: con `import Mathlib` cada archivo carga ~5.5 GB y `lake build` fallaba por falta de memoria en una máquina de 8 GB (`failed to allocate`). La lista única está en `DEFAULT_IMPORTS` de `app/tools/lean_check.py` | Maricharmen |
| [x] | Commit de `lean/lakefile.toml`, `lean/lean-toolchain`, `lean/lake-manifest.json`, `lean/Verificar.lean` y `lean/Verificar/` (sin `lean/.lake/`) | Hectorzz626 |
| [x] | Confirmar que `/health` muestra `lean: true` (2026-12-06) | |
| [ ] | Decidir si se mezcla la rama `lean-setup` (fija OpenTelemetry < 1.46 en `requirements.txt`): abrir PR | FernandoLoza |

### Probar el verificador con Lean real

Probado el 2026-12-06 con Lean v4.37.0-rc2. Cada verificación tarda 7–15 s (la primera ~30 s, mientras se cargan los módulos).

| ✔ | Tarea | Quién |
|---|---|---|
| [x] | Una prueba correcta pasa, p. ej. enunciado `∀ n : ℕ, n + 0 = n` con prueba `intro n; simp` | |
| [x] | Un enunciado con factorial pasa (desde 2026-12-06 el verificador agrega `open scoped Nat`), p. ej. `((4 : ℕ)! = 24)` con prueba `decide` | |
| [x] | Una prueba con `sorry` se rechaza antes de llamar a Lean | |
| [x] | Una prueba incorrecta devuelve el error de Lean en `errors` | |
| [x] | Revisar que el formato de `#print axioms` y de los errores coincide con lo que espera `parse_axioms` / `parse_errors`; ajustar si no | |
| [x] | Medir cuánto tarda cada verificación: 7–15 s con imports concretos. Si el agente necesita ir más rápido, usar el REPL de Lean | |
| [x] | Agregar `tests/test_lean_real.py` que se salte (`pytest.skip`) si Lean no está instalado | |

### Corpus de Lean (`data/lean/`)

Cómo se indexan (`chunk_sections`): un chunk por sección `## …` y, además,
**un chunk por cada lema** que aparezca como firma `theorem Nombre …` sin
`:=` dentro de un bloque ```` ```lean ````. Ese chunk lleva el título de la
sección, la firma y los párrafos que mencionan `` `Nombre` ``, y guarda
`lean_name` en los metadatos. No hace falta escribir líneas `lean:`.
Con el apunte 07 actual salen 7 chunks de sección + 51 de lema.

| ✔ | Tarea | Quién |
|---|---|---|
| [x] | `06_lean_tacticas.md` (apunte propio, 7 secciones) | Hectorzz626 |
| [x] | `07_mathlib_lemas.md` (51 lemas en 7 secciones, redactado a mano; no se usó script de extracción) | Hectorzz626 |
| [x] | `08_ejemplos_lean.md` + `lean/Verificar/Ejemplos.lean` (21 ejemplos; `lake build Verificar.Ejemplos` sin errores el 2026-12-04) | Hectorzz626 |
| [x] | **Validar los 51 nombres del apunte 07 con la Mathlib instalada** (2026-12-06). Fallaban 3 y se corrigieron: `ZMod.natCast_zmod_eq_zero_iff_dvd` → `ZMod.natCast_eq_zero_iff`, y `Nat.ArithmeticFunction.*` → `ArithmeticFunction.*` (también en el 06). Si editan el 07: `python scripts/generar_check_lemas.py` y `lake build` | Maricharmen |
| [x] | Revisar que los **enunciados** del 07 coinciden con Mathlib: `python scripts/verificar_enunciados.py` compila cada firma contra el lema real. 50/50 coinciden; se corrigió `legendreSym.quadratic_reciprocity_one_mod_four` (su conclusión es `legendreSym q p = legendreSym p q`) | |
| [ ] | (Opcional) Descripciones en lenguaje natural tomadas de Herald (`FrenzyMath/Herald_statements`, Apache 2.0). Ojo: está fijado a Lean v4.11 y algunos nombres cambiaron | |
| [x] | Completar la tabla de Lean en `data/FUENTES.md` | |
| [x] | Indexar: `POST /ingest` con `{"corpus": "lean"}` (73 chunks). Ojo: los apuntes llegaban con CRLF y se perdían los 51 chunks de lema; corregido en `ingest.read_bytes` y con `.gitattributes` | |

---

## Fase 3 — Agente (`/prove`)

Base: el agente ReAct del curso (`Agentic programming/project/react`).
Los esquemas `ProveRequest`, `ProveResponse` y `Step` ya están en `app/schemas.py`.

| ✔ | Tarea | Quién |
|---|---|---|
| [x] | `app/agent/prompt.py`: instrucciones, lista de herramientas y formato Pensamiento / Acción / Observación / Respuesta final | |
| [x] | `app/agent/parse.py`: extraer la acción y sus argumentos (JSON) de la salida de Gemini | |
| [x] | `app/agent/loop.py`: bucle hasta Respuesta final o `max_intentos` | |
| [x] | Herramientas: `buscar_teoria`, `buscar_lema`, `calc.*`, `buscar_contraejemplo`, `verificar_lean` | |
| [x] | Flujo: formalizar el enunciado → buscar contraejemplos con SymPy → buscar lemas → escribir la prueba → Lean → reintentar con el error | |
| [x] | Regla: **nunca** decir "demostrado" sin `LeanResult.ok == True` | |
| [x] | Implementar `POST /prove` (y `POST /formalize`) en `app/main.py` | |
| [ ] | (Opcional) Que el agente también conteste preguntas de cálculo (`calc:` en `pruebas/preguntas.yaml`) | |
| [x] | Pestaña **Demostrar** en la UI: enunciado, enunciado en Lean para confirmar, traza en desplegables, veredicto ✅/❌ y código Lean | |
| [x] | Pruebas con LLM y Lean falsos (`tests/test_agent.py`) (como `tests/test_rag_api.py`) | |
| [x] | Que `/prove` y la pestaña Demostrar avisen claro si Lean no está instalado (`lean: false` en `/health`) en vez de fallar | |
| [x] | Tiempo: cada intento tarda 7–15 s en Lean + Gemini; con 5 intentos son minutos. Mostrar progreso en la UI (o un límite de tiempo total) | |
| [ ] | Evaluación: ~10 problemas de teoría de números de miniF2F (Apache 2.0) en `pruebas/` y medir cuántos verifica | |

---

## Fase 4 — Entrega

### Evidencias (capturas o screencast)

| ✔ | Evidencia | Quién |
|---|---|---|
| [x] | Streamlit con una respuesta **con citas** y scores (`docs/evidencias/02_…`) | |
| [x] | La misma pregunta con `curl` contra FastAPI (`03_curl_query.txt`) | |
| [x] | Una pregunta **fuera de dominio** (`04_…`) en la que el sistema se abstiene (mundial: filtro 1; Riemann: filtro 2) | |
| [x] | `/docs` mostrando `/health`, `/ingest` y `/query` (`01_docs_endpoints.jpg`) | |
| [x] | (Recomendado) Reiniciar la API y mostrar que el índice sigue ahí (`/sources` o una pregunta), para el criterio de Chroma persistente | |
| [x] | `/prove` con un enunciado verificado ✅ y uno falso ❌ (p. ej. "todo impar > 1 es primo" → contraejemplo 9) | |

### Reporte (una página)

Hecho en **`docs/REPORTE_ENTREGA.md`** (una página). `docs/REPORTE.md` es la versión larga.

| ✔ | Debe responder | Datos que ya tenemos |
|---|---|---|
| [x] | Dominio y tamaño del corpus | 5 docs de teoría, ~20 800 palabras, 90 chunks; `gemini-embedding-001` (3072 dim.) |
| [x] | Cómo particionamos y por qué | Por sección `##` y luego 300 palabras con 60 de solape; ningún chunk mezcla secciones; cada uno lleva título, `section` y `url` |
| [x] | Cómo decidimos abstenernos | Filtro 1: `MIN_SCORE = 0.65` (tema 0.726–0.792, ajenas 0.522–0.599). Filtro 2: Gemini responde `NO_EVIDENCIA` |
| [x] | Qué hace Google AI y qué hace Chroma | Google AI: embeddings y generación (Gemini). Chroma: guarda vectores + metadatos y hace k-NN coseno |
| [x] | Parte de Lean | Por qué hace falta verificación formal, reglas anti-trampa, resultados de la evaluación |

### Cierre

| ✔ | Tarea | Quién |
|---|---|---|
| [x] | Actualizar la tabla **Estado** del README | |
| [ ] | **Formato de entrega:** la rúbrica pide el código en `proyecto_final/` del repo del curso, y nosotros usamos un repo aparte. Preguntar al profesor si basta el enlace al repo o hay que copiarlo ahí | |
| [x] | Incluir en la entrega el corpus (ya está en `data/`) y `docs/REPORTE.md` / el reporte de una página | |
| [ ] | Probar el README desde cero en otra máquina (venv, `.env`, Lean, API, UI) | |
| [x] | Confirmar que no hay claves en el historial de git (revisado 2026-12-06: ni `.env` ni claves `AIza…`) | |
| [ ] | (Opcional) Docker Compose con servicios para la API y la UI | |

---

## Cosas que conviene saber

- **Python 3.12**: ChromaDB no es confiable en 3.14.
- **Cada quien su `.env`** con su propia `GOOGLE_API_KEY` (nunca se sube).
- **Cuota gratuita de Google AI**: `/ingest` tarda ~3 min porque los embeddings van en lotes de 20 y espera si llega un 429. Si aparece "Se agotó la cuota", esperen un minuto.
- **Latencia**: cada respuesta de `/query` tarda entre 15 y 40 s.
- **`chroma/` no se sube**: cada quien lo regenera con `/ingest`.
- **Pruebas**: `python -m pytest -q` (44 pruebas, no gastan cuota; 3 de ellas usan Lean real y se saltan si no está instalado).
- **Git**: los commits y pushes a `main` los hace la dueña del repo; si trabajas en algo, avísale o usa una rama.
