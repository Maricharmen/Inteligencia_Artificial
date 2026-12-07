"""Bucle del agente que demuestra: formalizar → contraejemplos → ReAct con Lean.

1. El enunciado en Lean viene de `formalize.py` (o lo confirma la persona).
2. Si hay una propiedad numérica, SymPy busca contraejemplos ANTES de gastar
   intentos de Lean. Si encuentra uno, el enunciado es falso y se termina.
3. Bucle ReAct: Gemini piensa, elige herramienta (buscar_teoria,
   buscar_lema, calcular, buscar_contraejemplo, verificar_lean) y lee la
   Observation, hasta Final Answer o agotar los intentos de Lean.

El veredicto lo decide el SISTEMA, no el modelo: "verificado" solo si Lean
aceptó una prueba (LeanResult.ok); "refutado" solo si SymPy encontró un
contraejemplo de la propiedad fijada en el paso 1.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any, Literal

from app.agent import prompt
from app.agent.formalize import Formalizacion
from app.agent.parse import lean_proof, parse
from app.config import settings
from app.rag import embed, generate, store
from app.schemas import Citation, Step
from app.tools import calc, lean_check

Veredicto = Literal["verificado", "refutado", "no_verificado"]
Brain = Callable[[str, str], str]  # (system, transcript) → una vuelta
Checker = Callable[[str, str], lean_check.LeanResult]  # (enunciado, prueba)
Search = Callable[[str, str, int], list[store.Hit]]  # (colección, consulta, k)

MAX_OBS = 1800  # caracteres de cada Observation (los errores de Lean pueden ser largos)
NO_VERIFICADO = ("⚠️ **Lean no aceptó ninguna demostración.** Lo que sigue es una idea del agente, "
                 "no una prueba verificada.\n\n")

TOOLS = {
    "buscar_teoria": "busca en los apuntes de teoría de números. Action Input: la consulta en español.",
    "buscar_lema": "busca lemas de Mathlib, tácticas y ejemplos de Lean. Action Input: la consulta "
                   "(en español o con nombres de Lean).",
    "calcular": 'herramientas de SymPy. Action Input: JSON {"herramienta": nombre, "args": {...}}. '
                "Herramientas: " + ", ".join(calc.TOOLS),
    "buscar_contraejemplo": 'prueba una propiedad con números. Action Input: JSON {"propiedad": '
                            '"(n**3 - n) % 6 == 0", "variable": "n", "desde": 0, "hasta": 1000}',
    "verificar_lean": "compila tu prueba con Lean. Action Input: SOLO las tácticas que van después de "
                      "`:= by`, una por línea (puedes usar un bloque ```lean). Responde VERIFICADO o el error.",
}


def gemini_brain(system: str, transcript: str) -> str:
    return generate.call_gemini(transcript, system=system, temperature=0.0,
                                stop=["\nObservation:", "\nObservation"])


def chroma_search(coleccion: str, consulta: str, k: int) -> list[store.Hit]:
    return store.query(coleccion, embed.embed_query(consulta), k)


@dataclass
class Resultado:
    veredicto: Veredicto
    enunciado_lean: str
    prueba_lean: str | None
    respuesta: str
    contraejemplo: Any = None
    citations: list[Citation] = field(default_factory=list)
    traza: list[Step] = field(default_factory=list)
    intentos_lean: int = 0


class _Agente:
    def __init__(self, enunciado: str, f: Formalizacion, max_intentos: int,
                 brain: Brain, checker: Checker, search: Search) -> None:
        self.enunciado, self.f, self.max_intentos = enunciado, f, max_intentos
        self.brain, self.checker, self.search = brain, checker, search
        self.citations: list[Citation] = []
        self.traza: list[Step] = []
        self.intentos = 0
        self.prueba_ok: str | None = None
        self.ultima_prueba: str | None = None
        self.ultimo_error: str = ""

    # --- herramientas -------------------------------------------------------

    def _buscar(self, coleccion: str, consulta: str, k: int) -> str:
        if not consulta.strip():
            return "La consulta está vacía."
        hits = self.search(coleccion, consulta, k)
        if not hits:
            return "Sin resultados (¿está indexado el corpus? POST /ingest)."
        partes = []
        for h in hits:
            n = len(self.citations) + 1
            self.citations.append(Citation(
                n=n, id=h.id, source=h.source, section=str(h.metadata.get("section", "")),
                url=str(h.metadata.get("url", "")), text=h.text, score=round(h.score, 4)))
            nombre = h.metadata.get("lean_name")
            cabecera = f"[{n}] {h.source} — {h.metadata.get('section', '')}" + (f" — `{nombre}`" if nombre else "")
            partes.append(f"{cabecera} (score {h.score:.2f})\n{h.text}")
        return "\n\n".join(partes)

    def _json(self, texto: str) -> dict:
        texto = texto.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
        data = json.loads(texto)
        if not isinstance(data, dict):
            raise ValueError("se esperaba un objeto JSON")
        return data

    def _verificar(self, entrada: str) -> str:
        if self.intentos >= self.max_intentos:
            return "Ya no quedan intentos de verificación. Da la Final Answer."
        prueba = lean_proof(entrada)
        if not prueba:
            return "La prueba está vacía."
        self.intentos += 1
        self.ultima_prueba = prueba
        r = self.checker(self.f.lean, prueba)
        quedan = self.max_intentos - self.intentos
        if r.ok:
            self.prueba_ok = prueba
            return f"VERIFICADO por Lean (axiomas: {', '.join(r.axioms) or 'ninguno'}). Da la Final Answer."
        motivo = r.rejected or "\n\n".join(r.errors) or "error desconocido"
        self.ultimo_error = motivo
        return f"NO VERIFICADO (quedan {quedan} intentos).\n{motivo}"

    def ejecutar(self, accion: str, entrada: str) -> str:
        try:
            if accion == "buscar_teoria":
                return self._buscar(settings.teoria_collection, entrada, 3)
            if accion == "buscar_lema":
                return self._buscar(settings.lean_collection, entrada, 4)
            if accion == "calcular":
                data = self._json(entrada)
                return json.dumps(calc.run(str(data.get("herramienta", "")), data.get("args") or {}),
                                  ensure_ascii=False, default=str)
            if accion == "buscar_contraejemplo":
                return json.dumps(calc.run("buscar_contraejemplo", self._json(entrada)),
                                  ensure_ascii=False, default=str)
            if accion == "verificar_lean":
                return self._verificar(entrada)
        except (ValueError, json.JSONDecodeError) as exc:
            return f"Entrada inválida para {accion}: {exc}"
        return f"Herramienta desconocida: {accion}. Disponibles: {', '.join(TOOLS)}"

    # --- bucle --------------------------------------------------------------

    def contraejemplo(self) -> Any:
        """Paso 2: prueba numérica obligatoria con la propiedad fijada al formalizar."""
        if not (self.f.propiedad and self.f.variable):
            return None
        args = {"propiedad": self.f.propiedad, "variable": self.f.variable,
                "desde": self.f.desde, "hasta": self.f.hasta}
        obs = calc.run("buscar_contraejemplo", args)
        self.traza.append(Step(thought="Antes de intentar una prueba, busco contraejemplos con números.",
                               action="buscar_contraejemplo", args=args, observation=obs))
        return obs.get("contraejemplo") if "error" not in obs else None

    def bucle(self) -> str | None:
        extra = ""
        if self.traza:
            extra = f"Prueba numérica previa: {json.dumps(self.traza[-1].observation, ensure_ascii=False)}"
        system = prompt.system(TOOLS)
        transcript = prompt.user(self.enunciado, self.f.lean, self.max_intentos, extra) + "\n\n"
        max_pasos = 4 * self.max_intentos + 4
        rechazos = 0
        for _ in range(max_pasos):
            raw = self.brain(system, transcript + "Thought:")
            try:
                d = parse(raw)
            except ValueError as exc:
                obs = f"Formato inválido ({exc}). Responde con Thought + Action + Action Input, o Thought + Final Answer."
                self.traza.append(Step(thought=raw.strip()[:500], observation=obs))
                transcript += f"Thought: {raw.strip()}\nObservation: {obs}\n\n"
                continue
            if d.done:
                quedan = self.max_intentos - self.intentos
                if self.prueba_ok is None and quedan > 0 and rechazos < 2:
                    # Rendirse antes de tiempo no vale: todavía hay intentos con Lean.
                    rechazos += 1
                    obs = (f"Todavía quedan {quedan} intentos y Lean no ha verificado ninguna prueba. "
                           "No des la Final Answer: corrige la prueba y llama a verificar_lean.")
                    self.traza.append(Step(thought=d.thought, action="final_rechazada", observation=obs))
                    transcript += (f"Thought: {d.thought}\nFinal Answer: {d.final_answer[:300]}\n"
                                   f"Observation: {obs}\n\n")
                    continue
                self.traza.append(Step(thought=d.thought, observation=None))
                return d.final_answer
            obs = self.ejecutar(d.action or "", d.action_input)
            args: dict[str, Any] = {"entrada": d.action_input}
            if d.action == "verificar_lean":
                args = {"prueba": lean_proof(d.action_input)}
            self.traza.append(Step(thought=d.thought, action=d.action, args=args, observation=obs))
            transcript += (f"Thought: {d.thought}\nAction: {d.action}\nAction Input: {d.action_input}\n"
                           f"Observation: {obs[:MAX_OBS]}\n\n")
            if self.prueba_ok is None and self.intentos >= self.max_intentos and d.action == "verificar_lean":
                transcript += "Se acabaron los intentos de verificación. Escribe ahora la Final Answer.\n\n"
        return None


def demostrar(enunciado: str, f: Formalizacion, max_intentos: int = 5, brain: Brain = gemini_brain,
              checker: Checker = lean_check.check, search: Search = chroma_search) -> Resultado:
    ag = _Agente(enunciado, f, max_intentos, brain, checker, search)

    contra = ag.contraejemplo()
    if contra is not None:
        respuesta = (f"El enunciado es **falso**: para ${f.variable} = {contra}$ la propiedad "
                     f"`{f.propiedad}` no se cumple (contraejemplo encontrado con SymPy). "
                     "No hace falta intentar una demostración.")
        return Resultado("refutado", f.lean, None, respuesta, contra, ag.citations, ag.traza, 0)

    final = ag.bucle()
    if ag.prueba_ok is not None:
        respuesta = final or "Lean verificó la demostración."
        return Resultado("verificado", f.lean, ag.prueba_ok, respuesta, None, ag.citations, ag.traza, ag.intentos)

    respuesta = final or "El agente no terminó dentro del número de pasos permitido."
    if ag.ultimo_error:
        respuesta += f"\n\nÚltimo error de Lean:\n```\n{ag.ultimo_error[:1500]}\n```"
    return Resultado("no_verificado", f.lean, ag.ultima_prueba, NO_VERIFICADO + respuesta,
                     None, ag.citations, ag.traza, ag.intentos)
