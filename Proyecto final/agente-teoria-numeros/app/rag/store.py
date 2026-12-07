"""ChromaDB persistente. Los vectores los calcula Google AI (embed.py), no Chroma."""

from __future__ import annotations

from dataclasses import dataclass

import chromadb

from app.config import settings
from app.rag.chunk import Chunk


@dataclass(frozen=True)
class Hit:
    id: str
    source: str
    text: str
    score: float  # similitud coseno: 1 = idéntico
    metadata: dict


_client: chromadb.ClientAPI | None = None


def client() -> chromadb.ClientAPI:
    global _client
    if _client is None:
        settings.chroma_dir.mkdir(parents=True, exist_ok=True)
        _client = chromadb.PersistentClient(path=str(settings.chroma_dir))
    return _client


def collection(name: str):
    # embedding_function=None: Chroma no debe usar su embedder por defecto.
    return client().get_or_create_collection(
        name=name, metadata={"hnsw:space": "cosine"}, embedding_function=None
    )


def add(name: str, chunks: list[Chunk], vectors: list[list[float]]) -> None:
    if not chunks:
        return
    collection(name).upsert(
        ids=[c.id for c in chunks],
        documents=[c.text for c in chunks],
        embeddings=vectors,
        metadatas=[{"source": c.source, "index": c.index, "title": c.title, **c.metadata} for c in chunks],
    )


def delete_source(name: str, source: str) -> None:
    collection(name).delete(where={"source": source})


def query(name: str, vector: list[float], top_k: int, source: str | None = None) -> list[Hit]:
    col = collection(name)
    if col.count() == 0:
        return []
    res = col.query(
        query_embeddings=[vector],
        n_results=min(top_k, col.count()),
        where={"source": source} if source else None,
        include=["documents", "metadatas", "distances"],
    )
    return [
        Hit(id=i, source=m.get("source", ""), text=d, score=1.0 - dist, metadata=m)
        for i, d, m, dist in zip(res["ids"][0], res["documents"][0], res["metadatas"][0], res["distances"][0])
    ]


def reset(name: str) -> None:
    try:
        client().delete_collection(name)
    except Exception:  # noqa: BLE001 - no existía
        pass


def sources(name: str) -> dict[str, int]:
    """Archivos indexados en la colección y cuántos chunks tiene cada uno."""
    out: dict[str, int] = {}
    for meta in collection(name).get(include=["metadatas"])["metadatas"]:
        src = meta.get("source", "?")
        out[src] = out.get(src, 0) + 1
    return dict(sorted(out.items()))


def counts() -> dict[str, int]:
    return {n: collection(n).count() for n in (settings.teoria_collection, settings.lean_collection)}
