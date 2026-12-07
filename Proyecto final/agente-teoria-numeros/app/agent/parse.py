"""Lee una vuelta del modelo: Thought + Action + Action Input, o Thought + Final Answer.

A diferencia del parser del curso, aquí NO se colapsan los espacios del
Action Input: las pruebas de Lean dependen de los saltos de línea y la sangría.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

_FINAL = re.compile(r"Final Answer:\s*(?P<answer>.*)\Z", re.IGNORECASE | re.DOTALL)
_ACTION = re.compile(r"Action:\s*(?P<action>[^\n]+)\n\s*Action Input:[ \t]*\n?(?P<input>.*)\Z",
                     re.IGNORECASE | re.DOTALL)
_THOUGHT = re.compile(r"Thought:[ \t]*(?P<thought>.*?)(?=\n\s*(?:Action|Final Answer):|\Z)",
                      re.IGNORECASE | re.DOTALL)


@dataclass(frozen=True)
class Decision:
    thought: str
    action: str | None = None
    action_input: str = ""
    final_answer: str | None = None

    @property
    def done(self) -> bool:
        return self.final_answer is not None


def parse(text: str) -> Decision:
    blob = _strip_fence(text.strip())
    # Si el modelo inventa una Observation, se descarta todo lo que sigue.
    blob = re.split(r"^\s*Observation\s*:", blob, maxsplit=1, flags=re.IGNORECASE | re.MULTILINE)[0].strip()
    if re.match(r"(?i)(action|final answer)\s*:", blob):
        blob = "Thought:\n" + blob  # el modelo se saltó el Thought
    elif not re.match(r"(?i)thought:", blob):
        blob = "Thought: " + blob
    thought_m = _THOUGHT.search(blob)
    thought = " ".join(thought_m.group("thought").split()) if thought_m else ""

    action = _ACTION.search(blob)
    final = _FINAL.search(blob)
    if action and (not final or action.start() < final.start()):
        name = action.group("action").strip().strip("*`[] ")
        raw_input = action.group("input")
        # Un Final Answer después de la acción no cuenta: primero va la Observation.
        raw_input = re.split(r"\n\s*Final Answer:", raw_input, maxsplit=1, flags=re.IGNORECASE)[0]
        return Decision(thought=thought, action=name, action_input=raw_input.strip())
    if final:
        return Decision(thought=thought, final_answer=final.group("answer").strip())
    raise ValueError("no se pudo leer la vuelta: falta 'Action' + 'Action Input' o 'Final Answer'")


def lean_proof(action_input: str) -> str:
    """Extrae las tácticas: quita cercas ```lean y un encabezado `theorem … := by` si lo copió."""
    text = action_input.strip()
    fence = re.search(r"```(?:lean4?)?\s*\n(.*?)```", text, flags=re.DOTALL)
    if fence:
        text = fence.group(1)
    header = re.match(r"\s*(?:theorem|lemma|example)\b.*?:=\s*by[ \t]*\n?", text, flags=re.DOTALL)
    if header:
        text = text[header.end():]
    lines = text.strip("\n").splitlines()
    indent = min((len(l) - len(l.lstrip()) for l in lines if l.strip()), default=0)
    return "\n".join(l[indent:] for l in lines).strip("\n")


def _strip_fence(blob: str) -> str:
    if blob.startswith("```") and blob.endswith("```"):
        blob = re.sub(r"^```\w*\s*", "", blob)
        blob = re.sub(r"\s*```$", "", blob)
    return blob.strip()
