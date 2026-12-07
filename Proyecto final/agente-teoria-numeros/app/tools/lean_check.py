"""Verificación de demostraciones con Lean 4 + Mathlib.

Reglas de seguridad (el LLM no puede hacer trampa):
1. El ENUNCIADO lo fija el sistema; el LLM solo escribe las tácticas que
   van después de `:= by`.
2. Se rechaza código con `sorry`, `admit`, `axiom`, `native_decide`,
   `#eval`, `IO`, `unsafe`, etc. antes de llamar a Lean.
3. Se añade `#print axioms objetivo` y solo se aceptan los axiomas
   estándar de Lean: propext, Classical.choice y Quot.sound.
4. Lean corre como subproceso con timeout, en lean/tmp/.
"""

from __future__ import annotations

import re
import shutil
import subprocess
import uuid
from dataclasses import dataclass, field
from pathlib import Path

from app.config import settings

THEOREM = "objetivo"
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
# Solo la parte de Mathlib que toca teoría de números elemental, más tácticas.
# `import Mathlib` completo carga ~5.5 GB por intento y no cabe en 8 GB de RAM.
DEFAULT_IMPORTS = (
    "Mathlib.Data.Nat.Prime.Infinite",
    "Mathlib.Data.Int.GCD",
    "Mathlib.Data.Nat.ModEq",
    "Mathlib.Data.ZMod.Basic",
    "Mathlib.Data.Nat.Totient",
    "Mathlib.Data.Nat.Factorization.Defs",
    "Mathlib.RingTheory.Coprime.Basic",
    "Mathlib.NumberTheory.ArithmeticFunction.Moebius",
    "Mathlib.NumberTheory.ArithmeticFunction.Totient",
    "Mathlib.FieldTheory.Finite.Basic",
    "Mathlib.NumberTheory.Wilson",
    "Mathlib.NumberTheory.LegendreSymbol.QuadraticReciprocity",
    "Mathlib.Algebra.BigOperators.Intervals",
    "Mathlib.Tactic.Ring",
    "Mathlib.Tactic.NormNum",
    "Mathlib.Tactic.Linarith",
    "Mathlib.Tactic.IntervalCases",
)
OPENS = "open scoped Nat"

# Palabras prohibidas en el enunciado y en la prueba.
FORBIDDEN = [
    r"\bsorry\b", r"\badmit\b", r"\baxiom\b", r"\bnative_decide\b", r"\bdecide\s*:=\s*true",
    r"#eval", r"#exit", r"#print", r"\brun_cmd\b", r"\brun_tac\b", r"\brun_elab\b",
    r"\bunsafe\b", r"\bimplemented_by\b", r"\bextern\b", r"\bIO\b", r"\bimport\b",
    r"\bset_option\b", r"\bmacro\b", r"\bsyntax\b", r"\belab\b", r"\bopaque\b",
    r"\bofReduceBool\b", r"\bLean\.ofReduceBool\b", r"\bnoncomputable\b",
]
_MODULE = re.compile(r"^Mathlib(\.[A-Z]\w*)*$")


@dataclass
class LeanResult:
    ok: bool
    errors: list[str] = field(default_factory=list)
    axioms: list[str] = field(default_factory=list)
    rejected: str | None = None  # motivo si se rechazó antes de llamar a Lean
    code: str = ""
    output: str = ""


def forbidden_in(text: str) -> str | None:
    for pattern in FORBIDDEN:
        match = re.search(pattern, text)
        if match:
            return match.group(0)
    return None


def build_file(statement: str, proof: str, imports: tuple[str, ...] = DEFAULT_IMPORTS) -> str:
    """Arma el archivo .lean. La prueba se indenta para que no pueda salir del bloque `by`."""
    for module in imports:
        if not _MODULE.match(module):
            raise ValueError(f"import no permitido: {module}")
    body = "\n".join("  " + line if line.strip() else "" for line in proof.strip("\n").splitlines())
    header = "\n".join(f"import {m}" for m in imports)
    # `n !` (factorial) y otras notaciones de teoría de números son `scoped` en Nat.
    return (f"{header}\n\n{OPENS}\n\n"
            f"theorem {THEOREM} : {statement.strip()} := by\n{body}\n\n#print axioms {THEOREM}\n")


def parse_axioms(output: str) -> list[str] | None:
    """Lee la salida de `#print axioms`. None si no aparece."""
    if f"'{THEOREM}' does not depend on any axioms" in output:
        return []
    match = re.search(rf"'{THEOREM}' depends on axioms: \[([^\]]*)\]", output)
    if not match:
        return None
    return [a.strip() for a in match.group(1).split(",") if a.strip()]


def parse_errors(output: str) -> list[str]:
    """Mensajes de error de Lean (cada uno puede ocupar varias líneas)."""
    errors: list[str] = []
    current: list[str] | None = None
    for line in output.splitlines():
        if re.match(r"^\S.*:\d+:\d+: (error|warning|info)", line):
            if current is not None:
                errors.append("\n".join(current))
            current = [line] if ": error" in line else None
        elif current is not None:
            current.append(line)
    if current is not None:
        errors.append("\n".join(current))
    return errors


def lean_available() -> bool:
    return shutil.which("lake") is not None and (settings.lean_dir / "lakefile.toml").exists()


def check(statement: str, proof: str, imports: tuple[str, ...] = DEFAULT_IMPORTS) -> LeanResult:
    for part, text in (("enunciado", statement), ("prueba", proof)):
        bad = forbidden_in(text)
        if bad:
            return LeanResult(ok=False, rejected=f"{part} contiene '{bad}', que no está permitido")
    try:
        code = build_file(statement, proof, imports)
    except ValueError as exc:
        return LeanResult(ok=False, rejected=str(exc))
    if not lean_available():
        return LeanResult(ok=False, rejected="Lean no está instalado o falta lean/lakefile.toml (ver README)", code=code)

    tmp = settings.lean_dir / "tmp"
    tmp.mkdir(exist_ok=True)
    path = tmp / f"intento_{uuid.uuid4().hex[:8]}.lean"
    path.write_text(code, encoding="utf-8")
    try:
        proc = subprocess.run(
            ["lake", "env", "lean", str(path.relative_to(settings.lean_dir))],
            cwd=settings.lean_dir, capture_output=True, text=True,
            encoding="utf-8", timeout=settings.lean_timeout,
        )
        output = (proc.stdout or "") + (proc.stderr or "")
    except subprocess.TimeoutExpired:
        return LeanResult(ok=False, errors=[f"Lean tardó más de {settings.lean_timeout} s"], code=code)
    finally:
        path.unlink(missing_ok=True)

    return judge(output, proc.returncode, code)


def judge(output: str, returncode: int, code: str = "") -> LeanResult:
    """Decide si la salida de Lean cuenta como demostración válida."""
    errors = parse_errors(output)
    axioms = parse_axioms(output)
    if returncode != 0 or errors:
        return LeanResult(ok=False, errors=errors or [output.strip()], axioms=axioms or [], code=code, output=output)
    if axioms is None:
        return LeanResult(ok=False, errors=["no se encontró la salida de #print axioms"], code=code, output=output)
    extra = sorted(set(axioms) - ALLOWED_AXIOMS)
    if extra:
        return LeanResult(ok=False, errors=[f"usa axiomas no permitidos: {', '.join(extra)}"],
                          axioms=axioms, code=code, output=output)
    return LeanResult(ok=True, axioms=axioms, code=code, output=output)
