"""Configuración leída de variables de entorno (.env)."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")


def _path(name: str, default: str) -> Path:
    value = Path(os.getenv(name, default))
    return value if value.is_absolute() else ROOT / value


@dataclass(frozen=True)
class Settings:
    google_api_key: str | None
    embed_model: str
    gen_model: str
    chroma_dir: Path
    lean_dir: Path
    lean_timeout: int
    top_k: int
    min_score: float
    chunk_words: int
    chunk_overlap: int
    data_dir: Path

    # Dos colecciones: apuntes en español (/query) y lemas de Mathlib (/prove).
    teoria_collection: str = "teoria"
    lean_collection: str = "lean_lemas"


def load_settings() -> Settings:
    return Settings(
        google_api_key=os.getenv("GOOGLE_API_KEY") or None,
        embed_model=os.getenv("EMBED_MODEL", "gemini-embedding-001"),
        gen_model=os.getenv("GEN_MODEL", "gemini-3.6-flash"),
        chroma_dir=_path("CHROMA_DIR", "chroma"),
        lean_dir=_path("LEAN_DIR", "lean"),
        lean_timeout=int(os.getenv("LEAN_TIMEOUT", "120")),
        top_k=int(os.getenv("TOP_K", "4")),
        min_score=float(os.getenv("MIN_SCORE", "0.65")),
        chunk_words=int(os.getenv("CHUNK_WORDS", "300")),
        chunk_overlap=int(os.getenv("CHUNK_OVERLAP", "60")),
        data_dir=ROOT / "data",
    )


settings = load_settings()
