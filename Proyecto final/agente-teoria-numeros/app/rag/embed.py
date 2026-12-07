"""Cliente de embeddings de Google AI.

El MISMO modelo incrusta documentos y preguntas; solo cambia el task_type.
"""

from __future__ import annotations

import time

import httpx

from google import genai
from google.genai import errors, types

from app.config import settings

# Cada chunk de 300 palabras son ~650 tokens. La capa gratuita limita los
# tokens por minuto, así que se mandan lotes chicos (~13k tokens) y, si la
# API responde 429, se espera a que se renueve la ventana de un minuto.
BATCH = 20


def _client() -> genai.Client:
    if not settings.google_api_key:
        raise RuntimeError("Falta GOOGLE_API_KEY en .env")
    return genai.Client(api_key=settings.google_api_key, http_options=types.HttpOptions(timeout=60_000))


RETRYABLE = {429, 500, 503, 504}
WAITS = [0, 20, 45, 65, 65]  # segundos entre reintentos del mismo lote


def _embed(texts: list[str], task_type: str) -> list[list[float]]:
    client = _client()
    vectors: list[list[float]] = []
    for start in range(0, len(texts), BATCH):
        for wait in WAITS:
            time.sleep(wait)
            try:
                result = client.models.embed_content(
                    model=settings.embed_model,
                    contents=texts[start : start + BATCH],
                    config=types.EmbedContentConfig(task_type=task_type),
                )
                break
            except errors.APIError as exc:
                if exc.code not in RETRYABLE or wait == WAITS[-1]:
                    raise
            except httpx.TimeoutException as exc:
                if wait == WAITS[-1]:
                    raise RuntimeError("Google AI (embeddings) no respondió a tiempo") from exc
        vectors.extend(list(e.values) for e in result.embeddings)
    return vectors


def embed_documents(texts: list[str]) -> list[list[float]]:
    return _embed(texts, "RETRIEVAL_DOCUMENT")


def embed_query(text: str) -> list[float]:
    return _embed([text], "RETRIEVAL_QUERY")[0]
