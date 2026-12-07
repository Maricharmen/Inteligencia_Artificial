"""/ingest y /query de punta a punta, con embeddings y Gemini falsos (sin red ni clave)."""

from __future__ import annotations

import dataclasses
import hashlib
import math
import re

import chromadb
import pytest
from fastapi.testclient import TestClient

from app import main
from app.rag import embed, generate, ingest, store

DOCS = {
    "03_congruencias.md": """# Capítulo 3: Congruencias

> Tomado de Raji. Licencia CC BY.

## 3.05 Teoremas de Fermat, Euler y Wilson

Fuente: <https://ejemplo.org/3.05>

El pequeño teorema de Fermat dice que si p es primo y p no divide a a entonces a elevado a p menos uno es congruente con uno módulo p.
El teorema de Wilson dice que p divide a factorial de p menos uno más uno.
""",
    "01_divisibilidad.md": """# Capítulo 1

## 1.06 El Algoritmo de Euclides

El algoritmo de Euclides calcula el máximo común divisor con divisiones sucesivas.
""",
}


def fake_vector(text: str) -> list[float]:
    """Bolsa de palabras con hashing: suficiente para que la recuperación tenga sentido."""
    v = [0.0] * 1024
    for w in re.findall(r"\w+", text.lower()):
        if len(w) > 3:
            v[int(hashlib.md5(w.encode()).hexdigest(), 16) % 1024] += 1
    n = math.sqrt(sum(x * x for x in v)) or 1.0
    return [x / n for x in v]


@pytest.fixture
def client(tmp_path, monkeypatch):
    data = tmp_path / "data"
    (data / "teoria").mkdir(parents=True)
    (data / "lean").mkdir()
    for name, text in DOCS.items():
        (data / "teoria" / name).write_text(text, encoding="utf-8")

    cfg = dataclasses.replace(main.settings, data_dir=data, min_score=0.3, chunk_words=40, chunk_overlap=5)
    for mod in (main, ingest):
        monkeypatch.setattr(mod, "settings", cfg)
    monkeypatch.setattr(store, "_client", chromadb.PersistentClient(path=str(tmp_path / "chroma")))
    monkeypatch.setattr(embed, "embed_documents", lambda texts: [fake_vector(t) for t in texts])
    monkeypatch.setattr(embed, "embed_query", fake_vector)

    def fake_gemini(prompt: str) -> str:
        return "NO_EVIDENCIA" if "Riemann" in prompt else "Si $p$ es primo, $a^{p-1} \\equiv 1$ [1]."

    monkeypatch.setattr(generate, "call_gemini", fake_gemini)
    return TestClient(main.app)


def test_query_con_indice_vacio_da_409(client):
    r = client.post("/query", json={"question": "¿Qué es Fermat?"})
    assert r.status_code == 409


def test_pregunta_vacia_da_400(client):
    assert client.post("/query", json={"question": "   "}).status_code == 400


def test_ingest_y_query(client):
    r = client.post("/ingest", json={"corpus": "teoria"})
    assert r.status_code == 200
    body = r.json()
    assert body["documentos"] == 2 and body["chunks"] >= 2

    r = client.post("/query", json={"question": "¿Qué dice el pequeño teorema de Fermat?", "top_k": 2})
    out = r.json()
    assert r.status_code == 200 and not out["abstained"]
    assert "[1]" in out["answer"]
    first = out["citations"][0]
    assert first["n"] == 1 and first["source"] == "03_congruencias.md"
    assert first["section"].startswith("3.05") and first["url"] == "https://ejemplo.org/3.05"
    assert "Licencia" not in first["text"]  # el preámbulo de atribución no se indexa


def test_fuera_de_dominio_se_abstiene_por_score(client):
    client.post("/ingest", json={"corpus": "teoria"})
    out = client.post("/query", json={"question": "¿Quién ganó el mundial de futbol 2022?"}).json()
    assert out["abstained"] and out["answer"] == generate.ABSTENTION


def test_gemini_puede_abstenerse(client):
    client.post("/ingest", json={"corpus": "teoria"})
    out = client.post("/query", json={"question": "¿El teorema de Fermat demuestra la hipótesis de Riemann?"}).json()
    assert out["abstained"]


def test_reindexar_no_duplica_y_filtro_por_fuente(client):
    client.post("/ingest", json={"corpus": "teoria"})
    n1 = client.get("/health").json()["chroma"]["teoria"]
    client.post("/ingest", json={"corpus": "teoria"})
    assert client.get("/health").json()["chroma"]["teoria"] == n1
    out = client.post("/query", json={"question": "Fermat primo", "source": "01_divisibilidad.md"}).json()
    assert {c["source"] for c in out["citations"]} == {"01_divisibilidad.md"}


def test_subir_archivo(client):
    files = [("files", ("notas.md", "## Primos\nUn número primo tiene exactamente dos divisores.".encode(), "text/markdown"))]
    r = client.post("/ingest/files", files=files)
    assert r.status_code == 200 and r.json()["chunks"] == 1
    assert "notas.md" in client.get("/sources").json()["teoria"]
    bad = client.post("/ingest/files", files=[("files", ("x.exe", b"MZ", "application/octet-stream"))])
    assert bad.status_code == 400
