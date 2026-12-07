"""Paso 1 del agente: traducir el enunciado en español a Lean 4 (y a una
propiedad que SymPy pueda probar con números).

El enunciado en Lean lo fija ESTE paso, antes del bucle ReAct. El bucle solo
escribe tácticas: no puede cambiar el enunciado por uno más fácil. La UI lo
muestra para que la persona lo confirme o lo corrija antes de demostrar.
"""

from __future__ import annotations

import json
import re
from collections.abc import Callable
from dataclasses import dataclass

from app.rag import generate
from app.tools.lean_check import forbidden_in

SYSTEM = r"""Traduces enunciados de teoría de números elemental, escritos en español, a Lean 4 con Mathlib.

Responde SOLO un objeto JSON con estas claves:
- "lean": el enunciado en Lean 4, una sola expresión de tipo Prop, SIN `theorem`, SIN nombre y SIN `:=`.
- "propiedad": la misma afirmación como expresión de Python sobre UNA variable entera, para probarla
  con números; o null si tiene más de una variable libre o no se puede expresar así.
  Solo se permiten: + - * // % **, comparaciones, and/or/not, y las funciones
  gcd(a, b), isprime(n), phi(n), abs(x), divide(d, n).
- "variable": el nombre de esa variable (por ejemplo "n"), o null.
- "desde" y "hasta": rango de enteros donde tiene sentido probar la propiedad (por defecto 0 y 1000).
- "nota": una frase en español sobre decisiones de la traducción (ℕ o ℤ, casos excluidos), o "".

Convenciones de Lean:
- Naturales ℕ, enteros ℤ. "Divide" es `∣` (no `|`). Primo: `Nat.Prime p`. Factorial: `n !`.
- Congruencias: `a ≡ b [MOD n]` en ℕ, `a ≡ b [ZMOD n]` en ℤ. Máximo común divisor: `Nat.gcd a b`.
- Cuantifica todas las variables: `∀ n : ℤ, ...`.
- No uses `sorry`, `axiom`, `import`, `#eval` ni `set_option`.

Ejemplos:
"Para todo entero n, 6 divide a n³ − n" →
{"lean": "∀ n : ℤ, 6 ∣ n ^ 3 - n", "propiedad": "(n**3 - n) % 6 == 0", "variable": "n", "desde": -500, "hasta": 500, "nota": "n entero (ℤ)."}

"Todo número impar mayor que 1 es primo" →
{"lean": "∀ n : ℕ, n % 2 = 1 → 1 < n → Nat.Prime n", "propiedad": "not (n % 2 == 1 and n > 1) or isprime(n)", "variable": "n", "desde": 0, "hasta": 1000, "nota": ""}

"Si p es primo, a^p ≡ a (mod p)" →
{"lean": "∀ p a : ℕ, Nat.Prime p → a ^ p ≡ a [MOD p]", "propiedad": null, "variable": null, "desde": 0, "hasta": 1000, "nota": "Dos variables: no se prueba con números."}"""


@dataclass
class Formalizacion:
    lean: str
    propiedad: str | None = None
    variable: str | None = None
    desde: int = 0
    hasta: int = 1000
    nota: str = ""


Model = Callable[[str], str]


def _gemini(enunciado: str) -> str:
    return generate.call_gemini(enunciado, system=SYSTEM, temperature=0.0, json=True)


def parse(raw: str) -> Formalizacion:
    blob = raw.strip()
    blob = re.sub(r"^```(?:json)?\s*|\s*```$", "", blob)
    try:
        data = json.loads(blob)
    except json.JSONDecodeError as exc:
        raise ValueError(f"la formalización no es JSON válido: {exc}") from None
    lean = str(data.get("lean") or "").strip()
    if not lean:
        raise ValueError("la formalización no trae el enunciado en Lean")
    return Formalizacion(
        lean=lean,
        propiedad=(data.get("propiedad") or None),
        variable=(data.get("variable") or None),
        desde=int(data.get("desde", 0) or 0),
        hasta=int(data.get("hasta", 1000) or 1000),
        nota=str(data.get("nota") or ""),
    )


def validar(lean: str) -> str | None:
    """Motivo de rechazo del enunciado, o None si se puede usar."""
    bad = forbidden_in(lean)
    if bad:
        return f"el enunciado contiene '{bad}', que no está permitido"
    if ":=" in lean or re.match(r"\s*(theorem|lemma|example)\b", lean):
        return "el enunciado debe ser solo la proposición (sin `theorem` ni `:=`)"
    return None


def formalizar(enunciado: str, model: Model = _gemini) -> Formalizacion:
    f = parse(model(enunciado))
    motivo = validar(f.lean)
    if motivo:
        raise ValueError(motivo)
    return f
