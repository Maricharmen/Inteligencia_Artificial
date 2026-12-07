"""Genera lean/Verificar/Lemas.lean con un `#check @Nombre` por cada lema
citado en data/lean/07_mathlib_lemas.md.

`lake build` compila ese archivo (Verificar.lean lo importa): si un nombre no
existe en la Mathlib instalada, el build falla con `unknown identifier` y la
línea dice cuál es. Es la validación de los nombres del apunte 07.

Uso (desde la raíz del repo, después de editar el apunte 07):
    python scripts/generar_check_lemas.py
    cd lean ; lake build
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app.rag.chunk import lemma_signatures  # noqa: E402
from app.tools.lean_check import DEFAULT_IMPORTS  # noqa: E402

# Mismos imports que el verificador del agente (una sola lista para todo el proyecto).
IMPORTS = list(DEFAULT_IMPORTS)

FUENTE = ROOT / "data" / "lean" / "07_mathlib_lemas.md"
SALIDA = ROOT / "lean" / "Verificar" / "Lemas.lean"


def main() -> int:
    lemas = lemma_signatures(FUENTE.read_text(encoding="utf-8"))
    vistos: list[str] = []
    for nombre, _ in lemas:
        if nombre not in vistos:
            vistos.append(nombre)
    lineas = [
        "-- Generado por scripts/generar_check_lemas.py a partir de",
        "-- data/lean/07_mathlib_lemas.md. No editar a mano: editar el apunte y regenerar.",
        "-- Si `lake build` falla aquí, ese lema no existe (o cambió de nombre) en la Mathlib instalada.",
        "",
        *[f"import {m}" for m in IMPORTS],
        "",
        "open scoped Nat",
        "",
        *[f"#check @{n}" for n in vistos],
        "",
    ]
    SALIDA.write_text("\n".join(lineas), encoding="utf-8")
    print(f"{len(vistos)} lemas → {SALIDA.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
