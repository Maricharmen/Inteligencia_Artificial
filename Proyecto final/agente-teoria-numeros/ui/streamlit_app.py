"""UI en Streamlit. Solo habla con FastAPI (nunca con Chroma ni con Google AI).

Correr:  streamlit run ui/streamlit_app.py
"""

from __future__ import annotations

import json
import os

import httpx
import streamlit as st

API_URL = os.getenv("API_URL", "http://localhost:8000")

st.set_page_config(page_title="Agente de teoría de números", page_icon="🔢", layout="wide")
st.title("🔢 Agente de teoría de números")


def api(method: str, path: str, **kwargs):
    """Llama a la API y devuelve (json, error)."""
    try:
        r = httpx.request(method, f"{API_URL}{path}", timeout=600, **kwargs)
    except httpx.HTTPError:
        return None, f"No se pudo conectar con la API en {API_URL}. ¿Está corriendo uvicorn?"
    if r.status_code >= 400:
        try:
            detail = r.json().get("detail", r.text)
        except ValueError:
            detail = r.text
        return None, f"Error {r.status_code}: {detail}"
    return r.json(), None


def show_citations(citations: list[dict]) -> None:
    for c in citations:
        titulo = f"[{c['n']}] {c['source']}"
        if c.get("section"):
            titulo += f" — {c['section']}"
        with st.expander(f"{titulo}  ·  score {c['score']:.3f}"):
            st.markdown(c["text"])
            if c.get("url"):
                st.caption(f"Original: {c['url']}")


def show_answer(result: dict) -> None:
    if result["abstained"]:
        st.warning(result["answer"])
    else:
        st.markdown(result["answer"])
    if result.get("top_score") is not None:
        st.caption(f"Mejor score de recuperación: {result['top_score']:.3f}")
    if result["citations"]:
        st.markdown("**Fragmentos recuperados**")
        show_citations(result["citations"])


# --- Barra lateral: estado ------------------------------------------------

with st.sidebar:
    st.subheader("Estado")
    health, health_err = api("GET", "/health")
    if health_err:
        st.error(health_err)
    else:
        st.write("API:", "✅")
        st.write("GOOGLE_API_KEY:", "✅" if health["google_api_key"] else "❌ falta en .env")
        st.write("Lean:", "✅" if health["lean"] else "❌ no instalado")
        chroma = health["chroma"]
        if isinstance(chroma, dict):
            st.write(f"Chroma: teoría {chroma.get('teoria', 0)} chunks · lean {chroma.get('lean_lemas', 0)} chunks")
            if chroma.get("teoria", 0) == 0:
                st.info("El índice está vacío. Ve a **Ingestar**.")
        else:
            st.error(f"Chroma: {chroma}")

tab_query, tab_ingest, tab_prove, tab_calc = st.tabs(["Preguntar", "Ingestar", "Demostrar", "Calculadora"])

# --- Preguntar -------------------------------------------------------------

with tab_query:
    srcs, _ = api("GET", "/sources")
    opciones = ["(todos)"] + list((srcs or {}).get("teoria", {}))
    col1, col2 = st.columns([3, 1])
    filtro = col1.selectbox("Buscar en", opciones)
    top_k = col2.slider("top-k", 1, 10, 4)

    if "historial" not in st.session_state:
        st.session_state.historial = []
    for item in st.session_state.historial:
        with st.chat_message("user"):
            st.markdown(item["pregunta"])
        with st.chat_message("assistant"):
            if "error" in item:
                st.error(item["error"])
            else:
                show_answer(item["resultado"])

    pregunta = st.chat_input("Pregunta algo de teoría de números…")
    if pregunta is not None:
        item: dict = {"pregunta": pregunta}
        if not pregunta.strip():
            item["error"] = "Escribe una pregunta."
        else:
            body = {"question": pregunta, "top_k": top_k, "source": None if filtro == "(todos)" else filtro}
            with st.spinner("Buscando en el corpus…"):
                result, err = api("POST", "/query", json=body)
            item.update({"error": err} if err else {"resultado": result})
        st.session_state.historial.append(item)
        st.rerun()

    if st.session_state.historial and st.button("Borrar historial"):
        st.session_state.historial = []
        st.rerun()

# --- Ingestar --------------------------------------------------------------

with tab_ingest:
    st.subheader("Corpus del repositorio")
    st.caption("Indexa los archivos de `data/teoria/` (y `data/lean/`) con embeddings de Google AI.")
    c1, c2 = st.columns(2)
    corpus = c1.selectbox("Corpus", ["teoria", "lean", "todo"])
    reset = c2.checkbox("Borrar la colección antes", value=False)
    if st.button("Indexar corpus", type="primary"):
        with st.spinner("Calculando embeddings… puede tardar un minuto"):
            result, err = api("POST", "/ingest", json={"corpus": corpus, "reset": reset})
        if err:
            st.error(err)
        else:
            st.success(f"Indexados {result['documentos']} documentos en {result['chunks']} chunks.")
            st.json(result["detalle"])

    st.divider()
    st.subheader("Subir documentos")
    archivos = st.file_uploader("Archivos .md, .txt o .pdf", type=["md", "txt", "pdf"], accept_multiple_files=True)
    if st.button("Subir e indexar", disabled=not archivos):
        files = [("files", (f.name, f.getvalue(), f.type or "application/octet-stream")) for f in archivos]
        with st.spinner("Indexando…"):
            result, err = api("POST", "/ingest/files", files=files)
        if err:
            st.error(err)
        else:
            st.success(f"Indexados {result['documentos']} archivos en {result['chunks']} chunks.")

    st.divider()
    st.subheader("Archivos indexados")
    srcs, err = api("GET", "/sources")
    if err:
        st.error(err)
    elif not any(srcs.values()):
        st.info("Todavía no hay nada indexado.")
    else:
        for coleccion, archivos_idx in srcs.items():
            if archivos_idx:
                st.markdown(f"**{coleccion}**")
                st.table([{"archivo": k, "chunks": v} for k, v in archivos_idx.items()])

# --- Demostrar -------------------------------------------------------------

VEREDICTOS = {
    "verificado": ("success", "✅ Verificado por Lean"),
    "refutado": ("error", "❌ Falso: se encontró un contraejemplo"),
    "no_verificado": ("warning", "⚠️ No verificado: Lean no aceptó ninguna prueba"),
}

with tab_prove:
    st.caption("Pasos: escribe el enunciado, revisa su traducción a Lean y pulsa Demostrar. El agente "
               "busca contraejemplos, lemas y una prueba, y Lean la verifica. Solo cuenta como "
               "demostrado si Lean la acepta.")
    if not health_err and not health["lean"]:
        st.warning("Lean no está instalado en el servidor: no se puede verificar (ver `lean/LEEME.md`).")

    enunciado = st.text_area("Enunciado", placeholder="Para todo entero n, 6 divide a n³ − n", key="enunciado")
    if st.button("1. Traducir a Lean"):
        if not enunciado.strip():
            st.warning("Escribe un enunciado primero.")
        else:
            with st.spinner("Gemini traduce el enunciado…"):
                f, err = api("POST", "/formalize", json={"enunciado": enunciado})
            if err:
                st.error(err)
            else:
                st.session_state.formalizacion = f
                st.session_state.lean_edit = f["lean"]
                st.session_state.pop("prueba", None)

    f = st.session_state.get("formalizacion")
    if f:
        st.text_input("Enunciado en Lean (puedes corregirlo antes de demostrar)", key="lean_edit")
        if f.get("propiedad"):
            st.caption(f"Prueba numérica: `{f['propiedad']}` para {f['variable']} de {f['desde']} a {f['hasta']}")
        if f.get("nota"):
            st.caption(f"Nota: {f['nota']}")
        intentos = st.slider("Intentos de verificación con Lean", 1, 10, 5)
        if st.button("2. Demostrar", type="primary"):
            body = {"enunciado": enunciado, "max_intentos": intentos,
                    "formalizacion": {**f, "lean": st.session_state.lean_edit}}
            with st.spinner("El agente trabaja (cada intento con Lean tarda ~10 s; puede tardar unos minutos)…"):
                res, err = api("POST", "/prove", json=body)
            if err:
                st.error(err)
            else:
                st.session_state.prueba = res

    res = st.session_state.get("prueba")
    if res:
        tipo, texto = VEREDICTOS[res["veredicto"]]
        getattr(st, tipo)(f"**{texto}**  ·  intentos con Lean: {res['intentos_lean']}")
        st.markdown(res["respuesta"])
        if res.get("prueba_lean"):
            etiqueta = "Prueba en Lean (aceptada)" if res["verificado"] else "Último intento en Lean (rechazado)"
            st.markdown(f"**{etiqueta}**")
            cuerpo = "\n".join("  " + l for l in res["prueba_lean"].splitlines())
            st.code(f"theorem objetivo : {res['enunciado_lean']} := by\n{cuerpo}", language="lean")
        st.markdown(f"**Traza del agente** ({len(res['traza'])} pasos)")
        for i, paso in enumerate(res["traza"], 1):
            titulo = f"{i}. {paso['action'] or 'Respuesta final'}"
            with st.expander(titulo):
                if paso["thought"]:
                    st.markdown(f"**Pensamiento:** {paso['thought']}")
                if paso["args"]:
                    if paso["action"] == "verificar_lean":
                        st.code(paso["args"].get("prueba", ""), language="lean")
                    else:
                        st.json(paso["args"])
                if paso["observation"] is not None:
                    obs = paso["observation"]
                    if isinstance(obs, str):
                        st.text(obs)
                    else:
                        st.json(obs)
        if res["citations"]:
            st.markdown("**Fragmentos consultados**")
            show_citations(res["citations"])

# --- Calculadora -----------------------------------------------------------

with tab_calc:
    tools, err = api("GET", "/tools")
    if err:
        st.error(err)
    else:
        name = st.selectbox("Herramienta", list(tools), format_func=lambda n: tools[n])
        raw = st.text_area("Argumentos (JSON)", value='{"a": 7, "m": 26}' if name == "inverso_modular" else "{}")
        if st.button("Calcular"):
            try:
                args = json.loads(raw or "{}")
            except json.JSONDecodeError as exc:
                st.error(f"JSON inválido: {exc}")
            else:
                result, err = api("POST", "/calc", json={"tool": name, "args": args})
                if err:
                    st.error(err)
                else:
                    st.json(result)
