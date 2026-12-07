# Proyecto de Lean (Mathlib)

Aquí vive el proyecto de Lake que usa `app/tools/lean_check.py`.
Usa Lean 4 v4.37.0-rc2 y Mathlib v4.37.0-rc2 (ver el README principal, sección "Lean 4 + Mathlib"). Mathlib se descarga una sola vez en cada máquina.

El paquete se llama **`Verificar`**, no `lean`: un paquete llamado `lean`
tendría un módulo raíz `Lean`, que choca con la biblioteca del propio Lean.

## Qué compila `lake build`

`Verificar.lean` importa dos módulos, así que `lake build` sirve de prueba
del corpus de Lean:

| Módulo | Qué comprueba | Cómo se actualiza |
|---|---|---|
| `Verificar/Ejemplos.lean` | Los 21 ejemplos de `data/lean/08_ejemplos_lean.md` compilan | A mano, copiando los bloques del apunte 08 |
| `Verificar/Lemas.lean` | Los 51 lemas citados en `data/lean/07_mathlib_lemas.md` existen en la Mathlib instalada (`#check @Nombre`) | `python scripts/generar_check_lemas.py` (no editar a mano) |

Si `lake build` falla en `Lemas.lean` con `unknown identifier`, ese lema
cambió de nombre o no existe: corrijan el apunte 07 y regeneren.
`#check` solo prueba que el nombre existe; que el enunciado escrito en el
apunte coincida con el de Mathlib hay que revisarlo leyendo la salida.

```powershell
cd lean
lake exe cache get
lake build
```

El verificador del agente (`app/tools/lean_check.py`) no necesita este
build: compila cada intento con `lake env lean` en `lean/tmp/`, con
`open scoped Nat` y los imports de `DEFAULT_IMPORTS`.

## Memoria: no usar `import Mathlib`

`import Mathlib` carga toda Mathlib (~5.5 GB) en cada archivo. En una
máquina de 8 GB de RAM, `lake build` fallaba con `failed to allocate …`
porque compilaba `Ejemplos` y `Lemas` a la vez. Por eso los tres
(`Ejemplos.lean`, `Lemas.lean` y el verificador) importan solo los módulos
de teoría de números que usan. La lista única está en `DEFAULT_IMPORTS`
de `app/tools/lean_check.py`; si un ejemplo nuevo necesita otro módulo,
agréguenlo ahí (y en `Ejemplos.lean`).

No se suben: `.lake/` (Mathlib, varios GB) y `tmp/` (archivos que genera
el agente).
