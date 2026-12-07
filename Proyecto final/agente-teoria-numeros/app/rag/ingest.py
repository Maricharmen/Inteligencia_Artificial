"""Ingesta: archivo → texto → chunks → embeddings (Google AI) → Chroma.

Reindexar un archivo borra antes sus chunks viejos (por `source`), así que
se puede actualizar un documento sin reconstruir toda la colección.
"""

from __future__ import annotations

import io
from pathlib import Path

from app.config import settings
from app.rag import embed, store
from app.rag.chunk import Chunk, chunk_markdown, chunk_sections

EXTENSIONES = {".md", ".txt", ".pdf"}

# corpus → (colección de Chroma, carpeta en data/, tipo de chunking)
CORPUS = {
    "teoria": (settings.teoria_collection, "teoria", "markdown"),
    "lean": (settings.lean_collection, "lean", "secciones"),
}


def read_bytes(name: str, data: bytes) -> str:
    if name.lower().endswith(".pdf"):
        from pypdf import PdfReader

        reader = PdfReader(io.BytesIO(data))
        return "\n\n".join(page.extract_text() or "" for page in reader.pages)
    # Archivos con saltos de línea de Windows (CRLF): sin normalizar, las
    # expresiones regulares del chunking no ven los bloques ```lean.
    return data.decode("utf-8", errors="replace").replace("\r\n", "\n").replace("\r", "\n")


def make_chunks(source: str, text: str, kind: str) -> list[Chunk]:
    if kind == "secciones":
        return chunk_sections(source, text)
    return chunk_markdown(source, text, settings.chunk_words, settings.chunk_overlap)


def ingest_text(collection: str, source: str, text: str, kind: str = "markdown") -> int:
    """Indexa un documento y devuelve cuántos chunks guardó."""
    chunks = make_chunks(source, text, kind)
    store.delete_source(collection, source)
    if not chunks:
        return 0
    vectors = embed.embed_documents([c.text for c in chunks])
    store.add(collection, chunks, vectors)
    return len(chunks)


def ingest_corpus(corpus: str, reset: bool = False) -> dict:
    """Indexa todos los archivos de data/<carpeta>/ del corpus indicado."""
    collection, folder, kind = CORPUS[corpus]
    if reset:
        store.reset(collection)
    files = sorted(p for p in (settings.data_dir / folder).glob("*")
                   if p.suffix.lower() in EXTENSIONES and not p.name.startswith(("_", ".")))
    detalle = {}
    for path in files:
        detalle[path.name] = ingest_text(collection, path.name, read_bytes(path.name, path.read_bytes()), kind)
    return {"coleccion": collection, "documentos": len(files), "chunks": sum(detalle.values()), "detalle": detalle}


def ingest_upload(name: str, data: bytes, corpus: str = "teoria") -> int:
    collection, _, kind = CORPUS[corpus]
    if Path(name).suffix.lower() not in EXTENSIONES:
        raise ValueError(f"{name}: formato no soportado (usa .md, .txt o .pdf)")
    text = read_bytes(name, data)
    if not text.strip():
        raise ValueError(f"{name}: no se pudo extraer texto")
    return ingest_text(collection, Path(name).name, text, kind)
