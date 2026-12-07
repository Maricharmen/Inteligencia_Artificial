"""Comprueba que los ENUNCIADOS del apunte 07 coinciden con los de Mathlib.

`Lemas.lean` (#check) solo prueba que cada nombre existe. Este script va más
allá: por cada firma `theorem Nombre (args) : tipo` del apunte genera

    example (args) : tipo := by
      first | exact (Nombre ..) | (apply Nombre <;> assumption)

y lo compila con Lean. Si el enunciado escrito en el apunte no es el de
Mathlib (otro orden de hipótesis, otra forma), `exact` falla y el script lo
reporta. Los `def` se saltan.

Uso (desde la raíz del repo, con Lean instalado):
    python scripts/verificar_enunciados.py
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app.rag.chunk import lemma_signatures  # noqa: E402
from app.tools.lean_check import DEFAULT_IMPORTS, OPENS  # noqa: E402

FUENTE = ROOT / "data" / "lean" / "07_mathlib_lemas.md"
SALIDA = ROOT / "lean" / "tmp" / "Enunciados.lean"


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    texto = FUENTE.read_text(encoding="utf-8")
    lineas = [*(f"import {m}" for m in DEFAULT_IMPORTS), "", OPENS, ""]
    nombres: dict[int, str] = {}
    vistos = set()
    for nombre, firma in lemma_signatures(texto):
        if nombre in vistos:
            continue
        vistos.add(nombre)
        firma = " ".join(firma.split())
        m = re.match(rf"(theorem|lemma)\s+{re.escape(nombre)}\s*(.*)$", firma)
        if not m:
            print(f"(se salta) {nombre}: {firma[:60]}")
            continue
        nombres[len(lineas) + 1] = nombres[len(lineas) + 2] = nombre
        lineas.append(f"example {m.group(2)} := by")
        lineas.append(f"  first | exact ({nombre} ..) | (apply {nombre} <;> assumption)")
        lineas.append("")
    SALIDA.parent.mkdir(exist_ok=True)
    SALIDA.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    proc = subprocess.run(["lake", "env", "lean", str(SALIDA.relative_to(ROOT / "lean"))],
                          cwd=ROOT / "lean", capture_output=True, text=True, encoding="utf-8")
    salida = proc.stdout + proc.stderr
    malos = {}
    for linea in salida.splitlines():
        e = re.match(r"^\S+?:(\d+):\d+: error: (.*)", linea)
        if e and int(e.group(1)) in nombres:
            malos.setdefault(nombres[int(e.group(1))], e.group(2))
    print(f"{len(set(nombres.values()))} enunciados revisados, {len(malos)} no coinciden con Mathlib")
    for nombre, error in malos.items():
        print(f"  ✗ {nombre}: {error[:150]}")
    if proc.returncode and not malos:
        print(salida[-3000:])
    return 1 if malos or proc.returncode else 0


if __name__ == "__main__":
    sys.exit(main())
