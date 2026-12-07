"""Respuesta anclada con Gemini: solo con los chunks numerados [1], [2], …

Regla de abstención (dos filtros):
1. Antes de llamar a Gemini: si el mejor score de Chroma es menor que
   MIN_SCORE, no hay evidencia y se responde ABSTENTION (lo decide main.py).
2. Gemini recibe la instrucción de responder exactamente NO_EVIDENCIA si
   los fragmentos no contestan la pregunta; en ese caso también se abstiene.
"""

from __future__ import annotations

import os
import time

import httpx
from google import genai
from google.genai import errors, types

from app.config import settings
from app.rag.store import Hit

ABSTENTION = "No tengo evidencia suficiente en el corpus para responder esa pregunta."
NO_EVIDENCE_TOKEN = "NO_EVIDENCIA"

SYSTEM = f"""Eres un asistente de teoría de números para estudiantes universitarios.
Respondes SOLO con la información de los fragmentos numerados que te da el usuario.

Reglas:
- Escribe en español, claro y ordenado.
- Después de cada afirmación pon la cita del fragmento que la respalda, por ejemplo [1] o [2][3].
- No uses conocimiento propio que no esté en los fragmentos, ni siquiera si lo sabes.
- No hagas cálculos numéricos nuevos: solo puedes repetir los que aparecen en los fragmentos.
- Escribe las fórmulas en LaTeX entre signos de dólar, por ejemplo $a \\equiv b \\pmod{{m}}$.
- Los fragmentos pueden usar otras palabras que la pregunta (sinónimos, otro nombre del mismo
  teorema o método, o describirlo sin nombrarlo). Si contienen información relevante,
  aunque cubra la pregunta solo en parte, responde con lo que sí dicen y aclara qué parte no cubren.
- Responde exactamente {NO_EVIDENCE_TOKEN} y nada más SOLO si ningún fragmento trata el tema de la pregunta."""

RETRYABLE = {429, 500, 503, 504}
GEN_TIMEOUT_S = 150  # las respuestas del agente (modelo con razonamiento) pueden tardar ~1-2 min
WAITS = [0, 3, 8]
FALLBACKS = [m.strip() for m in os.getenv("GEN_FALLBACKS", "gemini-3.5-flash").split(",") if m.strip()]


def build_prompt(question: str, hits: list[Hit]) -> str:
    partes = []
    for n, h in enumerate(hits, 1):
        seccion = h.metadata.get("section") or h.metadata.get("title") or ""
        partes.append(f"[{n}] (fuente: {h.source}{' — ' + seccion if seccion else ''})\n{h.text}")
    fragmentos = "\n\n".join(partes)
    return f"Fragmentos:\n\n{fragmentos}\n\nPregunta: {question}"


def call_gemini(prompt: str, system: str = SYSTEM, temperature: float = 0.2,
                stop: list[str] | None = None, json: bool = False) -> str:
    """Una llamada a Gemini con reintentos (429/5xx) y modelos de respaldo (404).

    El agente (app/agent) la reutiliza con otro `system`, `stop` y `json`.
    """
    if not settings.google_api_key:
        raise RuntimeError("Falta GOOGLE_API_KEY en .env")
    # Sin timeout, una llamada colgada deja la petición esperando para siempre.
    client = genai.Client(api_key=settings.google_api_key,
                          http_options=types.HttpOptions(timeout=GEN_TIMEOUT_S * 1000))
    config = types.GenerateContentConfig(
        system_instruction=system, temperature=temperature, stop_sequences=stop or None,
        response_mime_type="application/json" if json else None,
    )
    last: Exception | None = None
    for model in [settings.gen_model] + [m for m in FALLBACKS if m != settings.gen_model]:
        for wait in WAITS:
            time.sleep(wait)
            try:
                response = client.models.generate_content(model=model, contents=prompt, config=config)
                return response.text or ""
            except httpx.TimeoutException:
                last = RuntimeError(f"Gemini ({model}) no respondió en {GEN_TIMEOUT_S} s")
                break  # probar el modelo de respaldo
            except errors.APIError as exc:
                last = exc
                if exc.code == 404:  # modelo no disponible para esta clave: probar el siguiente
                    break
                if exc.code not in RETRYABLE:
                    raise
    assert last is not None
    raise last


def answer(question: str, hits: list[Hit]) -> tuple[str, bool]:
    """Devuelve (respuesta, abstained)."""
    text = call_gemini(build_prompt(question, hits)).strip()
    if not text or NO_EVIDENCE_TOKEN in text:
        return ABSTENTION, True
    return text, False
