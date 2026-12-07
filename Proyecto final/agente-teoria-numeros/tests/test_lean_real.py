"""Verificador contra Lean real. Se salta si Lean no está instalado (ver lean/LEEME.md).

Cada caso tarda entre 7 y 30 s: Lean carga los módulos de Mathlib en cada intento.
"""

from __future__ import annotations

import pytest

from app.tools import lean_check as lc

pytestmark = pytest.mark.skipif(not lc.lean_available(), reason="Lean no está instalado")


def test_prueba_correcta_pasa():
    r = lc.check("∀ n : ℕ, n + 0 = n", "intro n\nsimp")
    assert r.ok, r.errors
    assert set(r.axioms) <= lc.ALLOWED_AXIOMS


def test_factorial_funciona_con_open_scoped_nat():
    assert lc.check("((6 : ℕ)! : ZMod 7) = -1", "decide").ok  # Wilson para p = 7


def test_prueba_incorrecta_devuelve_el_error_de_lean():
    r = lc.check("∀ n : ℕ, n + 1 = n", "intro n\nsimp")
    assert not r.ok and r.rejected is None
    assert any("error" in e for e in r.errors)
