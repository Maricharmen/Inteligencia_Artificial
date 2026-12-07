"""API (FastAPI). Streamlit solo habla con esta API.

Correr:  uvicorn app.main:app --reload --port 8000
Docs:    http://localhost:8000/docs
"""

from __future__ import annotations

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.concurrency import run_in_threadpool
from fastapi.middleware.cors import CORSMiddleware
from google.genai import errors as genai_errors

from app.config import settings
from app.agent import formalize as formalize_mod
from app.agent import loop as agent
from app.rag import embed, generate, ingest, store
from app.schemas import (
    CalcRequest,
    Formalizacion,
    FormalizeRequest,
    Citation,
    Health,
    IngestRequest,
    IngestResponse,
    ProveRequest,
    ProveResponse,
    QueryRequest,
    QueryResponse,
)
from app.tools import calc, lean_check

app = FastAPI(
    title="Agente de teoría de números",
    description="RAG sobre apuntes de teoría de números + cálculo con SymPy + verificación con Lean 4.",
    version="0.2.0",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8501", "http://127.0.0.1:8501"],
    allow_methods=["*"],
    allow_headers=["*"],
)


def _google_error(exc: Exception) -> HTTPException:
    """Errores de Google AI → 502/503 con un mensaje legible (nunca un 500 mudo)."""
    if isinstance(exc, RuntimeError):  # falta la clave o Google no respondió a tiempo
        return HTTPException(503, str(exc))
    if isinstance(exc, genai_errors.APIError) and exc.code == 429:
        return HTTPException(503, "Se agotó la cuota de Google AI. Espera un minuto y vuelve a intentar.")
    return HTTPException(502, f"Error de Google AI: {exc}")


@app.get("/health", response_model=Health)
def health() -> Health:
    try:
        chroma: dict[str, int] | str = store.counts()
    except Exception as exc:  # noqa: BLE001 - se reporta, no se oculta
        chroma = f"error: {exc}"
    return Health(
        status="ok",
        google_api_key=bool(settings.google_api_key),
        chroma=chroma,
        lean=lean_check.lean_available(),
    )


@app.post("/ingest", response_model=IngestResponse)
def ingest_corpus(req: IngestRequest) -> IngestResponse:
    """Indexa los archivos de data/teoria (y/o data/lean): chunks → embeddings de Google AI → Chroma."""
    corpus = ["teoria", "lean"] if req.corpus == "todo" else [req.corpus]
    docs, chunks, detalle = 0, 0, {}
    try:
        for c in corpus:
            r = ingest.ingest_corpus(c, reset=req.reset)
            docs += r["documentos"]
            chunks += r["chunks"]
            detalle.update({f"{c}/{k}": v for k, v in r["detalle"].items()})
    except (RuntimeError, genai_errors.APIError) as exc:
        raise _google_error(exc) from exc
    return IngestResponse(documentos=docs, chunks=chunks, detalle=detalle)


@app.post("/ingest/files", response_model=IngestResponse)
async def ingest_files(files: list[UploadFile] = File(...)) -> IngestResponse:
    """Sube archivos .md, .txt o .pdf y los indexa en la colección de teoría."""
    detalle = {}
    try:
        for f in files:
            name = f.filename or "sin_nombre"
            # La ingesta bloquea (llamadas a Google AI): se corre fuera del event loop.
            detalle[name] = await run_in_threadpool(ingest.ingest_upload, name, await f.read())
    except ValueError as exc:
        raise HTTPException(400, str(exc)) from exc
    except (RuntimeError, genai_errors.APIError) as exc:
        raise _google_error(exc) from exc
    return IngestResponse(documentos=len(detalle), chunks=sum(detalle.values()), detalle=detalle)


@app.get("/sources")
def sources() -> dict[str, dict[str, int]]:
    """Archivos indexados por colección y número de chunks de cada uno."""
    return {name: store.sources(name) for name in (settings.teoria_collection, settings.lean_collection)}


@app.post("/query", response_model=QueryResponse)
def query(req: QueryRequest) -> QueryResponse:
    """RAG: recupera top-k chunks de la teoría y Gemini responde solo con ellos, citando [n]."""
    question = req.question.strip()
    if not question:
        raise HTTPException(400, "La pregunta está vacía.")
    if store.collection(settings.teoria_collection).count() == 0:
        raise HTTPException(409, "El índice está vacío: ejecuta /ingest primero.")

    try:
        vector = embed.embed_query(question)
        hits = store.query(settings.teoria_collection, vector, req.top_k or settings.top_k, req.source)
    except (RuntimeError, genai_errors.APIError) as exc:
        raise _google_error(exc) from exc

    citations = [
        Citation(n=n, id=h.id, source=h.source, section=str(h.metadata.get("section", "")),
                 url=str(h.metadata.get("url", "")), text=h.text, score=round(h.score, 4))
        for n, h in enumerate(hits, 1)
    ]
    top = max((h.score for h in hits), default=None)
    if top is None or top < settings.min_score:
        return QueryResponse(answer=generate.ABSTENTION, citations=citations, abstained=True, top_score=top)

    try:
        answer, abstained = generate.answer(question, hits)
    except (RuntimeError, genai_errors.APIError) as exc:
        raise _google_error(exc) from exc
    return QueryResponse(answer=answer, citations=citations, abstained=abstained, top_score=top)


@app.get("/tools")
def tools() -> dict[str, str]:
    """Herramientas de cálculo disponibles para el agente."""
    return {name: desc for name, (_, desc) in calc.TOOLS.items()}


@app.post("/calc")
def run_calc(req: CalcRequest) -> dict:
    """Ejecuta una herramienta de SymPy directamente (útil para probar)."""
    if req.tool not in calc.TOOLS:
        raise HTTPException(404, f"herramienta desconocida: {req.tool}")
    return calc.run(req.tool, req.args)


@app.post("/formalize", response_model=Formalizacion)
def formalize(req: FormalizeRequest) -> Formalizacion:
    """Paso 1 del agente: traduce el enunciado a Lean (para que la persona lo confirme)."""
    if not req.enunciado.strip():
        raise HTTPException(400, "El enunciado está vacío.")
    try:
        f = formalize_mod.formalizar(req.enunciado.strip())
    except ValueError as exc:
        raise HTTPException(422, f"No se pudo formalizar: {exc}") from exc
    except (RuntimeError, genai_errors.APIError) as exc:
        raise _google_error(exc) from exc
    return Formalizacion(**f.__dict__)


@app.post("/prove", response_model=ProveResponse)
def prove(req: ProveRequest) -> ProveResponse:
    """Agente ReAct: formaliza, busca contraejemplos, busca lemas, escribe la prueba y la verifica con Lean.

    `verificado` es True solo si Lean aceptó la demostración (lo decide el sistema, no el modelo).
    """
    enunciado = req.enunciado.strip()
    if not enunciado:
        raise HTTPException(400, "El enunciado está vacío.")
    if not lean_check.lean_available():
        raise HTTPException(503, "Lean no está instalado en el servidor (ver lean/LEEME.md): no se puede verificar.")
    try:
        if req.formalizacion is not None:
            motivo = formalize_mod.validar(req.formalizacion.lean)
            if motivo:
                raise HTTPException(422, motivo)
            f = formalize_mod.Formalizacion(**req.formalizacion.model_dump())
        else:
            f = formalize_mod.formalizar(enunciado)
        r = agent.demostrar(enunciado, f, req.max_intentos)
    except ValueError as exc:
        raise HTTPException(422, f"No se pudo formalizar: {exc}") from exc
    except (RuntimeError, genai_errors.APIError) as exc:
        raise _google_error(exc) from exc
    return ProveResponse(
        veredicto=r.veredicto, verificado=r.veredicto == "verificado", enunciado_lean=r.enunciado_lean,
        prueba_lean=r.prueba_lean, respuesta=r.respuesta, contraejemplo=r.contraejemplo,
        intentos_lean=r.intentos_lean, formalizacion=Formalizacion(**f.__dict__),
        citations=r.citations, traza=r.traza,
    )
