"""Herramientas de cálculo de teoría de números (SymPy).

Todos los números que el agente reporta salen de aquí, nunca de la "memoria"
del LLM. Las funciones son fijas: no se evalúa código que venga del modelo.
`buscar_contraejemplo` acepta una expresión, pero la interpreta con un
evaluador propio sobre el AST que solo permite aritmética y unas pocas
funciones.
"""

from __future__ import annotations

import ast
import operator
from math import gcd, lcm
from typing import Any, Callable

from sympy import factorint, isprime, mod_inverse, primitive_root, totient
from sympy.functions.combinatorial.numbers import legendre_symbol
from sympy.ntheory import n_order
from sympy.ntheory.modular import crt

MAX_DIGITS = 40  # para factorizar: más dígitos podría tardar demasiado


class ToolError(ValueError):
    """Error de entrada que el agente debe ver como Observación, no como 500."""


def _int(x: Any, name: str = "n") -> int:
    try:
        return int(x)
    except (TypeError, ValueError):
        raise ToolError(f"{name} debe ser un entero, recibí {x!r}") from None


def _pos(x: Any, name: str) -> int:
    v = _int(x, name)
    if v < 1:
        raise ToolError(f"{name} debe ser positivo")
    return v


# --- Herramientas ---------------------------------------------------------

def factorizar(n: Any) -> dict:
    n = _pos(n, "n")
    if len(str(n)) > MAX_DIGITS:
        raise ToolError(f"n tiene más de {MAX_DIGITS} dígitos")
    f = factorint(n)
    texto = " · ".join(f"{p}^{e}" if e > 1 else str(p) for p, e in sorted(f.items())) or "1"
    return {"n": n, "factores": {str(p): e for p, e in f.items()}, "texto": texto}


def es_primo(n: Any) -> dict:
    n = _int(n)
    return {"n": n, "primo": bool(isprime(n))}


def mcd(a: Any, b: Any) -> dict:
    return {"mcd": gcd(_int(a, "a"), _int(b, "b"))}


def mcm(a: Any, b: Any) -> dict:
    return {"mcm": lcm(_int(a, "a"), _int(b, "b"))}


def euclides_extendido(a: Any, b: Any) -> dict:
    """mcd(a, b) = a·x + b·y, con los pasos de la división para explicarlos."""
    a, b = _int(a, "a"), _int(b, "b")
    pasos = []
    r0, r1, x0, x1, y0, y1 = a, b, 1, 0, 0, 1
    while r1 != 0:
        q = r0 // r1
        pasos.append(f"{r0} = {q}·{r1} + {r0 - q * r1}")
        r0, r1 = r1, r0 - q * r1
        x0, x1 = x1, x0 - q * x1
        y0, y1 = y1, y0 - q * y1
    return {"mcd": r0, "x": x0, "y": y0, "identidad": f"{r0} = {a}·({x0}) + {b}·({y0})", "pasos": pasos}


def inverso_modular(a: Any, m: Any) -> dict:
    a, m = _int(a, "a"), _pos(m, "m")
    if gcd(a, m) != 1:
        raise ToolError(f"{a} no tiene inverso módulo {m}: mcd({a}, {m}) = {gcd(a, m)} ≠ 1")
    return {"inverso": int(mod_inverse(a, m)), "modulo": m}


def potencia_mod(a: Any, e: Any, m: Any) -> dict:
    a, e, m = _int(a, "a"), _int(e, "e"), _pos(m, "m")
    if e < 0:
        return {"resultado": pow(inverso_modular(a, m)["inverso"], -e, m)}
    return {"resultado": pow(a, e, m)}


def phi(n: Any) -> dict:
    return {"n": _pos(n, "n"), "phi": int(totient(_pos(n, "n")))}


def orden(a: Any, m: Any) -> dict:
    a, m = _int(a, "a"), _pos(m, "m")
    if gcd(a, m) != 1:
        raise ToolError("el orden solo existe si mcd(a, m) = 1")
    return {"orden": int(n_order(a, m))}


def raiz_primitiva(n: Any) -> dict:
    n = _pos(n, "n")
    r = primitive_root(n)
    if r is None:
        raise ToolError(f"{n} no tiene raíces primitivas")
    return {"raiz_primitiva": int(r)}


def resolver_congruencia(a: Any, b: Any, m: Any) -> dict:
    """Resuelve a·x ≡ b (mod m)."""
    a, b, m = _int(a, "a"), _int(b, "b"), _pos(m, "m")
    d = gcd(a, m)
    if b % d != 0:
        return {"soluciones": [], "explicacion": f"mcd({a}, {m}) = {d} no divide a {b}: no hay solución"}
    m2 = m // d
    x0 = (b // d) * int(mod_inverse(a // d, m2)) % m2 if m2 > 1 else 0
    sols = [x0 + k * m2 for k in range(d)]
    return {"soluciones": sols, "modulo": m, "explicacion": f"d = {d} soluciones módulo {m}: x ≡ {x0} (mod {m2})"}


def tcr(residuos: list, modulos: list) -> dict:
    """Teorema chino del resto: x ≡ r_i (mod m_i)."""
    r = [_int(x, "residuo") for x in residuos]
    m = [_pos(x, "modulo") for x in modulos]
    if len(r) != len(m) or not r:
        raise ToolError("residuos y modulos deben tener la misma longitud (≥ 1)")
    res = crt(m, r)
    if res is None:
        return {"solucion": None, "explicacion": "el sistema no tiene solución"}
    x, mod = res
    return {"solucion": int(x), "modulo": int(mod)}


def legendre(a: Any, p: Any) -> dict:
    a, p = _int(a, "a"), _int(p, "p")
    if p < 3 or not isprime(p):
        raise ToolError("p debe ser un primo impar")
    return {"legendre": int(legendre_symbol(a % p, p))}


# --- Búsqueda de contraejemplos con un evaluador seguro -------------------

_BINOPS: dict[type, Callable] = {
    ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
    ast.FloorDiv: operator.floordiv, ast.Mod: operator.mod, ast.Pow: operator.pow,
}
_CMPS: dict[type, Callable] = {
    ast.Eq: operator.eq, ast.NotEq: operator.ne, ast.Lt: operator.lt,
    ast.LtE: operator.le, ast.Gt: operator.gt, ast.GtE: operator.ge,
}
_FUNCS: dict[str, Callable] = {
    "gcd": gcd, "mcd": gcd, "isprime": isprime, "es_primo": isprime,
    "phi": lambda n: int(totient(n)), "abs": abs,
    "divide": lambda d, n: n % d == 0,
}
MAX_EXP = 200


def _eval(node: ast.AST, env: dict[str, int]):
    if isinstance(node, ast.Expression):
        return _eval(node.body, env)
    if isinstance(node, ast.Constant) and isinstance(node.value, int):
        return node.value
    if isinstance(node, ast.Name):
        if node.id not in env:
            raise ToolError(f"variable desconocida: {node.id}")
        return env[node.id]
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.Not)):
        v = _eval(node.operand, env)
        return -v if isinstance(node.op, ast.USub) else not v
    if isinstance(node, ast.BinOp) and type(node.op) in _BINOPS:
        left, right = _eval(node.left, env), _eval(node.right, env)
        if isinstance(node.op, ast.Pow) and (right < 0 or right > MAX_EXP):
            raise ToolError(f"exponente fuera de rango (0..{MAX_EXP})")
        if isinstance(node.op, (ast.Mod, ast.FloorDiv)) and right == 0:
            raise ToolError("división entre cero")
        return _BINOPS[type(node.op)](left, right)
    if isinstance(node, ast.BoolOp):
        vals = (_eval(v, env) for v in node.values)
        return all(vals) if isinstance(node.op, ast.And) else any(vals)
    if isinstance(node, ast.Compare) and all(type(o) in _CMPS for o in node.ops):
        left = _eval(node.left, env)
        for op, comp in zip(node.ops, node.comparators):
            right = _eval(comp, env)
            if not _CMPS[type(op)](left, right):
                return False
            left = right
        return True
    if (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
            and node.func.id in _FUNCS and not node.keywords):
        return _FUNCS[node.func.id](*(_eval(a, env) for a in node.args))
    raise ToolError(f"expresión no permitida: {ast.dump(node)[:60]}")


def buscar_contraejemplo(propiedad: str, variable: str = "n", desde: Any = 0, hasta: Any = 1000) -> dict:
    """Evalúa `propiedad` para variable = desde..hasta y devuelve el primer caso falso.

    Ejemplo: buscar_contraejemplo("(n**3 - n) % 6 == 0", "n", 0, 1000)
    Funciones permitidas: gcd/mcd, isprime/es_primo, phi, abs, divide(d, n).
    """
    desde, hasta = _int(desde, "desde"), _int(hasta, "hasta")
    if not variable.isidentifier():
        raise ToolError("nombre de variable inválido")
    if hasta - desde > 100_000:
        raise ToolError("rango demasiado grande (máximo 100 000 valores)")
    try:
        tree = ast.parse(propiedad, mode="eval")
    except SyntaxError as exc:
        raise ToolError(f"sintaxis inválida: {exc.msg}") from None
    for v in range(desde, hasta + 1):
        if not _eval(tree, {variable: v}):
            return {"contraejemplo": v, "propiedad": propiedad, "revisados": v - desde + 1}
    return {"contraejemplo": None, "propiedad": propiedad, "revisados": hasta - desde + 1,
            "nota": "sin contraejemplos en el rango; esto NO es una demostración"}


# --- Registro para el agente y la API -------------------------------------

TOOLS: dict[str, tuple[Callable[..., dict], str]] = {
    "factorizar": (factorizar, "factorizar(n): factorización en primos"),
    "es_primo": (es_primo, "es_primo(n): ¿n es primo?"),
    "mcd": (mcd, "mcd(a, b): máximo común divisor"),
    "mcm": (mcm, "mcm(a, b): mínimo común múltiplo"),
    "euclides_extendido": (euclides_extendido, "euclides_extendido(a, b): mcd = a·x + b·y con pasos"),
    "inverso_modular": (inverso_modular, "inverso_modular(a, m): a⁻¹ mod m"),
    "potencia_mod": (potencia_mod, "potencia_mod(a, e, m): a^e mod m"),
    "phi": (phi, "phi(n): función φ de Euler"),
    "orden": (orden, "orden(a, m): orden multiplicativo de a módulo m"),
    "raiz_primitiva": (raiz_primitiva, "raiz_primitiva(n): menor raíz primitiva módulo n"),
    "resolver_congruencia": (resolver_congruencia, "resolver_congruencia(a, b, m): a·x ≡ b (mod m)"),
    "tcr": (tcr, "tcr(residuos, modulos): teorema chino del resto"),
    "legendre": (legendre, "legendre(a, p): símbolo de Legendre (a/p)"),
    "buscar_contraejemplo": (buscar_contraejemplo,
                             "buscar_contraejemplo(propiedad, variable, desde, hasta): prueba numérica"),
}


def run(name: str, args: dict) -> dict:
    """Ejecuta una herramienta por nombre. Los errores vuelven como {'error': ...}."""
    if name not in TOOLS:
        return {"error": f"herramienta desconocida: {name}. Disponibles: {', '.join(TOOLS)}"}
    try:
        return TOOLS[name][0](**args)
    except ToolError as exc:
        return {"error": str(exc)}
    except TypeError as exc:
        return {"error": f"argumentos inválidos para {name}: {exc}"}
