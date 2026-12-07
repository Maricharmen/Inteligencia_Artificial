"""Partición de documentos Markdown en chunks de palabras con solape.

Los documentos de Lean (data/lean/) se parten por sección `## ...`: cada
sección es un lema de Mathlib y no debe quedar cortada a la mitad.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Chunk:
    id: str
    source: str
    index: int
    text: str
    title: str = ""
    metadata: dict[str, str | int] = field(default_factory=dict)


def windows(words: list[str], size: int, overlap: int) -> list[list[str]]:
    """Ventanas de `size` palabras que se solapan `overlap` palabras."""
    if size < 1 or not 0 <= overlap < size:
        raise ValueError("se necesita size >= 1 y 0 <= overlap < size")
    if len(words) <= size:
        return [words] if words else []
    step = size - overlap
    out: list[list[str]] = []
    i = 0
    while True:
        out.append(words[i : i + size])
        if i + size >= len(words):
            return out
        i += step


def first_heading(text: str) -> str:
    match = re.search(r"^#\s+(.+)$", text, flags=re.MULTILINE)
    return match.group(1).strip() if match else ""


def chunk_words(source: str, text: str, size: int, overlap: int) -> list[Chunk]:
    title = first_heading(text)
    return [
        Chunk(id=f"{source}#{i}", source=source, index=i, text=" ".join(w), title=title)
        for i, w in enumerate(windows(text.split(), size, overlap))
    ]


def chunk_markdown(source: str, text: str, size: int, overlap: int) -> list[Chunk]:
    """Apuntes de teoría: primero por sección `## ...`, luego ventanas de palabras.

    Así un chunk nunca mezcla dos secciones. Cada chunk empieza con el título
    de su sección (ayuda al embedding) y guarda en metadatos `section` y, si
    la sección tiene una línea `Fuente: <url>`, también `url`.
    """
    title = first_heading(text)
    chunks: list[Chunk] = []
    for part in re.split(r"(?=^##\s)", text, flags=re.MULTILINE):
        lines = part.strip().splitlines()
        if not lines:
            continue
        section = ""
        if lines[0].startswith("## "):
            section = lines[0][3:].strip()
            lines = lines[1:]
        else:
            # Preámbulo: se descartan el título y la atribución de licencia.
            lines = [ln for ln in lines if not ln.startswith(("#", "> Tomado de"))]
        url = ""
        body: list[str] = []
        for ln in lines:
            m = re.match(r"^Fuente:\s*<?([^>\s]+)>?\s*$", ln.strip())
            if m:
                url = m.group(1)
            else:
                body.append(ln)
        words = " ".join(body).split()
        for w in windows(words, size, overlap):
            meta: dict[str, str | int] = {"section": section}
            if url:
                meta["url"] = url
            prefix = f"{section}\n" if section else ""
            i = len(chunks)
            chunks.append(Chunk(id=f"{source}#{i}", source=source, index=i,
                                text=prefix + " ".join(w), title=title, metadata=meta))
    return chunks


_LEAN_BLOCK = re.compile(r"```lean\n(.*?)```", flags=re.S)
_SIGNATURE = re.compile(r"^(?:theorem|lemma|def)\s+([\w.'!?]+)")


def lemma_signatures(text: str) -> list[tuple[str, str]]:
    """(nombre, enunciado) de los lemas listados en bloques ```lean.

    Solo cuenta firmas de catálogo (sin `:=`): son lemas de Mathlib citados,
    no ejemplos con demostración. Un enunciado sigue en las líneas
    indentadas hasta una línea en blanco o el siguiente `theorem`.
    """
    out: list[tuple[str, str]] = []
    for block in _LEAN_BLOCK.findall(text):
        current: list[str] = []
        for line in block.splitlines() + [""]:
            starts = _SIGNATURE.match(line)
            if current and (starts or not line.strip()):
                sig = "\n".join(current)
                if ":=" not in sig:
                    out.append((_SIGNATURE.match(sig).group(1), sig))
                current = []
            if starts:
                current = [line]
            elif current and line.strip():
                current.append(line)
    return out


def chunk_sections(source: str, text: str) -> list[Chunk]:
    """Apuntes de Lean: un chunk por sección `## ...` y uno más por cada lema.

    - Chunk de sección (`kind = seccion`): la sección completa, con sus
      definiciones, ejemplos y ejercicios.
    - Chunk de lema (`kind = lema`, `lean_name`): título de la sección, la
      firma del lema y los párrafos de la sección que lo mencionan. Así una
      búsqueda devuelve el lema concreto y no un bloque con siete.
    - Si una sección tiene una línea `lean: Nombre.del.lema`, se guarda como
      `lean_name` del chunk de sección.
    """
    title = first_heading(text)
    chunks: list[Chunk] = []

    def add(body: str, meta: dict[str, str | int]) -> None:
        i = len(chunks)
        chunks.append(Chunk(id=f"{source}#{i}", source=source, index=i, text=body, title=title, metadata=meta))

    for part in re.split(r"(?=^##\s)", text, flags=re.MULTILINE):
        part = part.strip()
        if not part.startswith("##"):
            continue
        heading = part.splitlines()[0][3:].strip()
        meta: dict[str, str | int] = {"section": heading, "kind": "seccion"}
        name = re.search(r"^lean:\s*`?([\w.']+)`?", part, flags=re.MULTILINE)
        if name:
            meta["lean_name"] = name.group(1)
        add(part, meta)

        prose = _LEAN_BLOCK.sub("", part.split("### Ejercicios")[0])
        paragraphs = [p.strip() for p in re.split(r"\n\s*\n", prose) if p.strip() and not p.startswith("##")]
        for lemma, signature in lemma_signatures(part):
            related = [p for p in paragraphs if f"`{lemma}`" in p]
            body = f"## {heading}\n\n```lean\n{signature}\n```"
            if related:
                body += "\n\n" + "\n\n".join(related)
            add(body, {"section": heading, "kind": "lema", "lean_name": lemma})
    return chunks
