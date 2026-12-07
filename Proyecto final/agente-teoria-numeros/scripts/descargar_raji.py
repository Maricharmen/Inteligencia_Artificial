"""Descarga capítulos de "Teoría de números elementales (Raji)" de LibreTexts
Español y los guarda como Markdown en data/teoria/.

Licencia del libro: CC BY (W. Raji; traducción de LibreTexts). La atribución
se escribe al inicio de cada archivo y en data/FUENTES.md.

Uso (desde la raíz del repo, con el venv activado):
    python scripts/descargar_raji.py                 # capítulos 1 a 5
    python scripts/descargar_raji.py --capitulos 3   # solo el 3
    python scripts/descargar_raji.py --sin-cache     # vuelve a descargar

El HTML descargado se guarda en .cache/raji/ para no repetir peticiones.
La traducción es automática: revisen el texto después de generarlo.
"""

from __future__ import annotations

import argparse
import hashlib
import re
import sys
import time
import unicodedata
from pathlib import Path
from urllib.parse import unquote

import httpx
from bs4 import BeautifulSoup, NavigableString, Tag

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "teoria"
CACHE = ROOT / ".cache" / "raji"

BOOK = (
    "https://espanol.libretexts.org/Bookshelves/Matematicas/"
    "Combinatoria_y_Matematicas_Discretas/Teor%C3%ADa_de_n%C3%BAmeros_elementales_(Raji)"
)
ENGLISH = "https://math.libretexts.org/Bookshelves/Combinatorics_and_Discrete_Mathematics/Elementary_Number_Theory_(Raji)"
HEADERS = {"User-Agent": "agente-teoria-numeros/0.1 (proyecto escolar; descarga del corpus)"}
PAUSA = 1.0  # segundos entre peticiones, para no saturar el sitio

# Correcciones seguras de la traducción automática (palabra completa).
GLOSARIO = {
    r"\b[Pp]rime\b": "primo",
    r"\b[Pp]rimes\b": "primos",
    r"\bDéjese ser un\b": "Sea",
    r"\bDéjese ser\b": "Sea",
    r"\bDejar (\$[^$]+\$) ser\b": r"Sea \1",
    r"\bdejar (\$[^$]+\$) ser\b": r"sea \1",
    r"\bAlgoritmo Euclidiana\b": "Algoritmo de Euclides",
    r"\balgoritmo euclidiano\b": "algoritmo de Euclides",
    r"\bteorema del resto chino\b": "teorema chino del resto",
    r"\bprincipio de ordenación de pozos\b": "principio del buen orden",
}

# Nombres de archivo estables por capítulo (los demás usan un slug del título).
NOMBRES = {
    1: "01_divisibilidad_euclides_induccion",
    2: "02_numeros_primos",
    3: "03_congruencias_fermat_euler_tcr",
    4: "04_funciones_aritmeticas",
    5: "05_raices_primitivas_residuos_cuadraticos",
}


# --- Descarga --------------------------------------------------------------

def get(url: str, client: httpx.Client, usar_cache: bool) -> str:
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / (hashlib.sha1(url.encode()).hexdigest()[:16] + ".html")
    if usar_cache and path.exists():
        return path.read_text(encoding="utf-8")
    time.sleep(PAUSA)
    r = client.get(url)
    r.raise_for_status()
    path.write_text(r.text, encoding="utf-8")
    return r.text


def subpaginas(html: str, base: str) -> list[str]:
    """Enlaces directos a subpáginas de `base`, en el orden en que aparecen (sin Front Matter)."""
    prefijo = re.escape(base.rstrip("/") + "/")
    vistos: list[str] = []
    for url in re.findall(rf'href="({prefijo}[^"/]+)"', html):
        nombre = unquote(url.rsplit("/", 1)[1])
        if nombre.startswith(("00:", "zz:")) or url in vistos:
            continue
        vistos.append(url)
    return vistos


def titulo_de(url: str) -> str:
    return unquote(url.rsplit("/", 1)[1]).replace("_", " ")


# --- HTML -> Markdown ------------------------------------------------------

def math(span: Tag) -> str:
    tex = span.get_text()
    tex = re.sub(r"^\\\[(.*)\\\]$", r"$$\1$$", tex.strip(), flags=re.S)
    tex = re.sub(r"^\\\((.*)\\\)$", r"$\1$", tex, flags=re.S)
    return f" {tex} "


def inline(node: Tag | NavigableString) -> str:
    if isinstance(node, NavigableString):
        return str(node)
    if node.name == "span" and node.get("translate") == "no":
        return math(node)
    if node.name in ("strong", "b"):
        return f"**{''.join(inline(c) for c in node.children).strip()}**"
    if node.name in ("em", "i"):
        return f"*{''.join(inline(c) for c in node.children).strip()}*"
    if node.name in ("img", "script", "style", "button"):
        return ""
    if node.name == "br":
        return "\n"
    return "".join(inline(c) for c in node.children)


def limpiar(texto: str) -> str:
    texto = texto.replace("\xa0", " ")
    texto = re.sub(r"[ \t]+", " ", texto)
    texto = re.sub(r" ([.,;:)])", r"\1", texto)
    texto = re.sub(r"\( ", "(", texto)
    for patron, reemplazo in GLOSARIO.items():
        texto = re.sub(patron, reemplazo, texto)
    return texto.strip()


def bloques(node: Tag) -> list[str]:
    out: list[str] = []
    for child in node.children:
        if isinstance(child, NavigableString):
            if child.strip():
                out.append(limpiar(str(child)))
            continue
        if not isinstance(child, Tag) or child.name in ("script", "style"):
            continue
        clases = " ".join(child.get("class", []))
        if child.name == "p" and "box-legend" in clases:
            continue  # se usa como título de la caja
        if child.name == "div" and re.search(r"box", clases):
            leyenda = child.find(class_="box-legend")
            titulo = limpiar(leyenda.get_text()) if leyenda else "Nota"
            cuerpo = "\n>\n> ".join(b.replace("\n", "\n> ") for b in bloques(child))
            out.append(f"> **{titulo}.** {cuerpo}")
        elif child.name in ("h1", "h2", "h3", "h4", "h5"):
            out.append(f"### {limpiar(inline(child))}")
        elif child.name in ("ul", "ol"):
            for i, li in enumerate(child.find_all("li", recursive=False), 1):
                marca = f"{i}." if child.name == "ol" else "-"
                out.append(f"{marca} {limpiar(inline(li))}")
        elif child.name == "table":
            filas = [" | ".join(limpiar(inline(c)) for c in tr.find_all(["td", "th"])) for tr in child.find_all("tr")]
            out.append("\n".join(filas))
        elif child.name in ("div", "section"):
            out.extend(bloques(child))
        else:
            texto = limpiar(inline(child))
            if texto:
                out.append(texto)
    return out


def seccion_md(html: str, titulo: str, url: str) -> str:
    soup = BeautifulSoup(html, "html.parser")
    content = soup.find("section", class_="mt-content-container")
    if content is None:
        raise RuntimeError(f"no encontré el contenido en {url}")
    for basura in content.select("script, style, .mt-guide-content, .autoattribution"):
        basura.decompose()
    cuerpo = "\n\n".join(b for b in bloques(content) if b)
    return f"## {titulo}\n\nFuente: <{url}>\n\n{cuerpo}\n"


# --- Programa --------------------------------------------------------------

def slug(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "_", texto.lower()).strip("_")[:40]


def atribucion(titulo: str, url: str) -> str:
    return (
        f"# {titulo}\n\n"
        f"> Tomado de *Teoría de números elementales* de **Wissam Raji**, traducido por "
        f"LibreTexts Español ({url}). Original en inglés: {ENGLISH}. "
        f"Licencia **CC BY**. Texto convertido a Markdown y con correcciones menores "
        f"de la traducción automática por el equipo del proyecto.\n\n"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--capitulos", type=int, nargs="+", default=[1, 2, 3, 4, 5])
    parser.add_argument("--sin-cache", action="store_true", help="ignora .cache/raji y vuelve a descargar")
    args = parser.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # la consola de Windows usa cp1252

    OUT.mkdir(parents=True, exist_ok=True)
    total = 0
    with httpx.Client(headers=HEADERS, follow_redirects=True, timeout=30) as client:
        indice = get(BOOK, client, not args.sin_cache)
        capitulos = {int(titulo_de(u).split(":")[0]): u for u in subpaginas(indice, BOOK)
                     if titulo_de(u).split(":")[0].isdigit()}
        for n in args.capitulos:
            if n not in capitulos:
                print(f"capítulo {n}: no existe (hay {sorted(capitulos)})", file=sys.stderr)
                continue
            url_cap = capitulos[n]
            titulo_cap = titulo_de(url_cap).split(":", 1)[1].strip()
            html_cap = get(url_cap, client, not args.sin_cache)
            partes = [atribucion(f"Capítulo {n}: {titulo_cap}", url_cap)]
            for url_sec in subpaginas(html_cap, url_cap):
                titulo_sec = limpiar(titulo_de(url_sec).replace(":", "", 1))
                print(f"  {titulo_sec}")
                partes.append(seccion_md(get(url_sec, client, not args.sin_cache), titulo_sec, url_sec))
            texto = "\n".join(partes)
            path = OUT / f"{NOMBRES.get(n, f'{n:02d}_{slug(titulo_cap)}')}.md"
            path.write_text(texto, encoding="utf-8")
            palabras = len(texto.split())
            total += palabras
            print(f"capítulo {n} → {path.relative_to(ROOT)} ({palabras} palabras)")
    print(f"total: {total} palabras")
    return 0


if __name__ == "__main__":
    sys.exit(main())
