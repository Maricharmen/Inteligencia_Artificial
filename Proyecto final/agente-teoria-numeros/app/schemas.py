"""Modelos de entrada y salida de la API (aparecen en /docs)."""

from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, Field


class Health(BaseModel):
    status: str
    google_api_key: bool
    chroma: dict[str, int] | str
    lean: bool


class CalcRequest(BaseModel):
    tool: str = Field(examples=["inverso_modular"])
    args: dict[str, Any] = Field(default_factory=dict, examples=[{"a": 7, "m": 26}])


class Citation(BaseModel):
    n: int = Field(description="Número que usa la respuesta: [n]")
    id: str
    source: str
    section: str = ""
    url: str = ""
    text: str
    score: float


class IngestRequest(BaseModel):
    corpus: Literal["teoria", "lean", "todo"] = "teoria"
    reset: bool = Field(False, description="Borra la colección antes de indexar")


class IngestResponse(BaseModel):
    documentos: int
    chunks: int
    detalle: dict[str, int]


class QueryRequest(BaseModel):
    question: str = Field(examples=["¿Qué dice el pequeño teorema de Fermat?"])
    top_k: int | None = Field(None, ge=1, le=10)
    source: str | None = Field(None, description="Consultar solo los chunks de este archivo")


class QueryResponse(BaseModel):
    answer: str
    citations: list[Citation]
    abstained: bool
    top_score: float | None = None


class Formalizacion(BaseModel):
    lean: str = Field(description="Enunciado en Lean 4 (solo la proposición)", examples=["∀ n : ℤ, 6 ∣ n ^ 3 - n"])
    propiedad: str | None = Field(None, description="La misma afirmación en Python, para buscar contraejemplos",
                                  examples=["(n**3 - n) % 6 == 0"])
    variable: str | None = Field(None, examples=["n"])
    desde: int = 0
    hasta: int = 1000
    nota: str = ""


class FormalizeRequest(BaseModel):
    enunciado: str = Field(examples=["Para todo entero n, 6 divide a n³ − n"])


class ProveRequest(BaseModel):
    enunciado: str = Field(description="Enunciado en español", examples=["Para todo entero n, 6 divide a n³ − n"])
    formalizacion: Formalizacion | None = Field(
        None, description="Enunciado en Lean ya confirmado (de /formalize). Si falta, se formaliza aquí.")
    max_intentos: int = Field(5, ge=1, le=10, description="Intentos de verificación con Lean")


class Step(BaseModel):
    thought: str = ""
    action: str | None = None
    args: dict[str, Any] | None = None
    observation: Any = None


class ProveResponse(BaseModel):
    veredicto: Literal["verificado", "refutado", "no_verificado"]
    verificado: bool = Field(description="True solo si Lean aceptó la prueba")
    enunciado_lean: str | None
    prueba_lean: str | None
    respuesta: str
    contraejemplo: Any = None
    intentos_lean: int = 0
    formalizacion: Formalizacion | None = None
    citations: list[Citation]
    traza: list[Step]
