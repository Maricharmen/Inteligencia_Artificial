"""Agente de /prove con Gemini, Lean y Chroma falsos (sin red, sin Lean, sin cuota)."""

from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from app import main
from app.agent import formalize, loop
from app.agent.parse import lean_proof, parse
from app.rag.store import Hit
from app.tools.lean_check import LeanResult

F_VERDADERO = formalize.Formalizacion(lean="∀ n : ℤ, 6 ∣ n ^ 3 - n", propiedad="(n**3 - n) % 6 == 0",
                                      variable="n", desde=-50, hasta=50)
F_FALSO = formalize.Formalizacion(lean="∀ n : ℕ, n % 2 = 1 → 1 < n → Nat.Prime n",
                                  propiedad="not (n % 2 == 1 and n > 1) or isprime(n)", variable="n")


def guion(*vueltas: str):
    """Brain falso: devuelve las vueltas en orden y guarda lo que recibió."""
    vistos: list[str] = []

    def brain(system: str, transcript: str) -> str:
        vistos.append(transcript)
        return vueltas[min(len(vistos) - 1, len(vueltas) - 1)]

    brain.vistos = vistos  # type: ignore[attr-defined]
    return brain


def lean_falso(prueba_buena: str):
    def checker(enunciado: str, prueba: str) -> LeanResult:
        if prueba.strip() == prueba_buena:
            return LeanResult(ok=True, axioms=["propext"])
        return LeanResult(ok=False, errors=["intento.lean:5:2: error: unsolved goals"])
    return checker


def busqueda_falsa(coleccion: str, consulta: str, k: int) -> list[Hit]:
    return [Hit(id="07#3", source="07_mathlib_lemas.md", text="theorem Int.emod_emod_of_dvd ...",
                score=0.81, metadata={"section": "Congruencias", "lean_name": "Int.emod_emod_of_dvd"})]


# --- parser -------------------------------------------------------------------

def test_parse_conserva_saltos_de_linea_de_la_prueba():
    d = parse("Pruebo inducción.\nAction: verificar_lean\nAction Input:\n```lean\nintro n\n  omega\n```")
    assert d.action == "verificar_lean"
    assert lean_proof(d.action_input) == "intro n\n  omega"


def test_parse_final_answer_y_observation_inventada():
    assert parse("Thought: listo\nFinal Answer: Es cierto por $x$.").final_answer == "Es cierto por $x$."
    d = parse("Thought: busco\nAction: buscar_lema\nAction Input: Fermat\nObservation: inventada")
    assert d.action_input == "Fermat"


def test_lean_proof_quita_el_encabezado_copiado():
    assert lean_proof("theorem objetivo : 1 = 1 := by\n  rfl") == "rfl"


# --- formalización ------------------------------------------------------------

def test_formalizar_rechaza_enunciados_con_trampa():
    with pytest.raises(ValueError, match="sorry"):
        formalize.formalizar("x", model=lambda _: '{"lean": "sorry"}')
    with pytest.raises(ValueError, match="theorem"):
        formalize.formalizar("x", model=lambda _: '{"lean": "theorem t : True := trivial"}')


def test_formalizar_lee_json():
    f = formalize.formalizar("x", model=lambda _: '```json\n{"lean": "∀ n : ℕ, n + 0 = n", "propiedad": null}\n```')
    assert f.lean == "∀ n : ℕ, n + 0 = n" and f.propiedad is None


# --- bucle --------------------------------------------------------------------

def test_contraejemplo_termina_sin_llamar_a_gemini_ni_a_lean():
    def nunca(*_):
        raise AssertionError("no debía llamarse")
    r = loop.demostrar("Todo impar > 1 es primo", F_FALSO, brain=nunca, checker=nunca, search=nunca)
    assert r.veredicto == "refutado" and r.contraejemplo == 9


def test_verificado_despues_de_corregir_con_el_error_de_lean():
    brain = guion(
        "Busco un lema.\nAction: buscar_lema\nAction Input: divisibilidad módulo 6",
        "Intento.\nAction: verificar_lean\nAction Input:\nintro n\nsimp",
        "Corrijo.\nAction: verificar_lean\nAction Input:\n```lean\nintro n\ndecide\n```",
        "Thought: listo\nFinal Answer: Se verifica caso por caso [1].",
    )
    r = loop.demostrar("6 | n^3 - n", F_VERDADERO, brain=brain,
                       checker=lean_falso("intro n\ndecide"), search=busqueda_falsa)
    assert r.veredicto == "verificado" and r.prueba_lean == "intro n\ndecide"
    assert r.intentos_lean == 2 and r.citations[0].source == "07_mathlib_lemas.md"
    assert "unsolved goals" in brain.vistos[2]  # el error de Lean llegó al modelo


def test_nunca_dice_verificado_si_lean_no_acepto():
    brain = guion("Intento.\nAction: verificar_lean\nAction Input:\nsimp",
                  "Thought: ya\nFinal Answer: Queda demostrado.")
    r = loop.demostrar("x", F_VERDADERO, max_intentos=2, brain=brain,
                       checker=lean_falso("otra cosa"), search=busqueda_falsa)
    assert r.veredicto == "no_verificado"
    assert r.respuesta.startswith(loop.NO_VERIFICADO)
    assert "unsolved goals" in r.respuesta


def test_respeta_max_intentos():
    brain = guion("Intento.\nAction: verificar_lean\nAction Input:\nsimp")
    calls: list[str] = []

    def checker(e, p):
        calls.append(p)
        return LeanResult(ok=False, errors=["error"])
    r = loop.demostrar("x", F_VERDADERO, max_intentos=3, brain=brain, checker=checker, search=busqueda_falsa)
    assert len(calls) == 3 and r.veredicto == "no_verificado"


def test_calcular_y_formato_invalido_no_rompen_el_bucle():
    brain = guion("sin formato",
                  'Calculo.\nAction: calcular\nAction Input: {"herramienta": "potencia_mod", "args": {"a": 3, "e": 100, "m": 7}}',
                  "Thought: ya\nFinal Answer: no pude.")
    r = loop.demostrar("x", formalize.Formalizacion(lean="True"), brain=brain,
                       checker=lean_falso("-"), search=busqueda_falsa)
    assert "Formato inválido" in r.traza[0].observation
    assert '"resultado": 4' in r.traza[1].observation or "4" in r.traza[1].observation


# --- API ----------------------------------------------------------------------

def test_prove_api_refuta_con_formalizacion_confirmada(monkeypatch):
    monkeypatch.setattr(main.lean_check, "lean_available", lambda: True)
    c = TestClient(main.app)
    r = c.post("/prove", json={"enunciado": "Todo impar > 1 es primo", "formalizacion": F_FALSO.__dict__})
    assert r.status_code == 200, r.text
    assert r.json()["veredicto"] == "refutado" and r.json()["verificado"] is False


def test_prove_api_sin_lean_responde_503(monkeypatch):
    monkeypatch.setattr(main.lean_check, "lean_available", lambda: False)
    r = TestClient(main.app).post("/prove", json={"enunciado": "x"})
    assert r.status_code == 503


def test_prove_api_rechaza_enunciado_lean_con_sorry(monkeypatch):
    monkeypatch.setattr(main.lean_check, "lean_available", lambda: True)
    r = TestClient(main.app).post("/prove", json={"enunciado": "x", "formalizacion": {"lean": "sorry"}})
    assert r.status_code == 422


def test_parse_sin_thought():
    d = parse("Action: buscar_lema\nAction Input: Wilson")
    assert d.thought == "" and d.action == "buscar_lema" and d.action_input == "Wilson"


def test_no_acepta_rendirse_con_intentos_disponibles():
    brain = guion("Intento.\nAction: verificar_lean\nAction Input:\nsimp",
                  "Thought: me rindo\nFinal Answer: no sé.",
                  "Otra vez.\nAction: verificar_lean\nAction Input:\ndecide",
                  "Thought: listo\nFinal Answer: verificado.")
    r = loop.demostrar("x", F_VERDADERO, brain=brain, checker=lean_falso("decide"), search=busqueda_falsa)
    assert r.veredicto == "verificado"
    assert any(s.action == "final_rechazada" for s in r.traza)
