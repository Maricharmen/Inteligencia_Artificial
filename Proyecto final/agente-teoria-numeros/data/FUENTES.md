# Fuentes del corpus

Cada documento de `data/` aparece aquí con su origen y licencia.
No se usa material con derechos que no podamos compartir.

## Teoría (`data/teoria/`)

Generados con `python scripts/descargar_raji.py` a partir de
**Teoría de números elementales**, de **Wissam Raji** (American University
of Beirut), en la traducción de **LibreTexts Español**. Licencia
**CC BY** (el original en inglés se publicó con CC BY 3.0 a través del
Open Textbook Challenge de Saylor).

- Traducción: <https://espanol.libretexts.org/Bookshelves/Matematicas/Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)>
- Original: <https://math.libretexts.org/Bookshelves/Combinatorics_and_Discrete_Mathematics/Elementary_Number_Theory_(Raji)>

Cambios del equipo: conversión de HTML a Markdown, correcciones de la
traducción automática (glosario en el script y revisión manual).

| Archivo | Capítulo del libro | Secciones |
|---|---|---|
| `teoria/01_divisibilidad_euclides_induccion.md` | 1 Introducción | 1.1–1.7 |
| `teoria/02_numeros_primos.md` | 2 Números primos | 2.1–2.7 |
| `teoria/03_congruencias_fermat_euler_tcr.md` | 3 Congruencias | 3.1–3.5 |
| `teoria/04_funciones_aritmeticas.md` | 4 Funciones multiplicativas | 4.1–4.4 |
| `teoria/05_raices_primitivas_residuos_cuadraticos.md` | 5 Raíces primitivas y residuos cuadráticos | 5.1–5.7 |

Cada sección del Markdown conserva el enlace a su página original.

## Lean (`data/lean/`)

| Archivo | Origen | Licencia |
|---|---|---|
| `lean/06_lean_tacticas.md` | Apunte propio del equipo | Autoría propia |
| `lean/07_mathlib_lemas.md` | Nombres y enunciados de lemas de [Mathlib](https://github.com/leanprover-community/mathlib4), copiados a mano de su documentación; descripciones en español redactadas por el equipo | Enunciados: Apache 2.0 (Mathlib). Descripciones: autoría propia |
| `lean/08_ejemplos_lean.md` | Ejemplos del equipo al estilo de [*Mathematics in Lean*](https://github.com/leanprover-community/mathematics_in_lean), cap. 5, adaptados a los apuntes 01–05 | Apache 2.0 (MIL) / autoría propia |

Versión de referencia: Lean 4 y Mathlib v4.37.0-rc2 (ver `lean/lean-toolchain`).
Los nombres del apunte 07 se validan con `lake build` (archivo generado
`lean/Verificar/Lemas.lean`).
