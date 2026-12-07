"""Muestra el mejor score de recuperación para las preguntas de pruebas/preguntas.yaml.

Sirve para elegir MIN_SCORE: debe quedar por ENCIMA de los scores de las
preguntas imposibles y por DEBAJO de los de las preguntas del tema.

Uso (con .env configurado y el índice ya creado con /ingest):
    python scripts/calibrar_umbral.py
    python scripts/calibrar_umbral.py --pregunta "¿Qué es un residuo cuadrático?"
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.config import ROOT, settings  # noqa: E402
from app.rag import embed, store  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pregunta", action="append", help="pregunta extra (se puede repetir)")
    parser.add_argument("--top-k", type=int, default=settings.top_k)
    args = parser.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    casos = yaml.safe_load((ROOT / "pruebas" / "preguntas.yaml").read_text(encoding="utf-8"))["query"]
    casos += [{"pregunta": p, "espera": "?"} for p in args.pregunta or []]
    if store.collection(settings.teoria_collection).count() == 0:
        print("El índice está vacío: ejecuta /ingest primero.")
        return 1

    print(f"MIN_SCORE actual: {settings.min_score}\n")
    for caso in casos:
        hits = store.query(settings.teoria_collection, embed.embed_query(caso["pregunta"]), args.top_k)
        top = hits[0].score if hits else 0.0
        decision = "responde" if top >= settings.min_score else "se abstiene"
        print(f"{top:.3f}  {decision:12} (espera: {caso['espera']})  {caso['pregunta']}")
        if hits:
            print(f"        → {hits[0].source} — {hits[0].metadata.get('section', '')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
