from app.rag.chunk import chunk_sections, chunk_words, windows


def test_ventanas_con_solape():
    w = [str(i) for i in range(10)]
    assert windows(w, 4, 1) == [w[0:4], w[3:7], w[6:10]]
    assert windows([], 4, 1) == []


def test_chunk_words_guarda_titulo():
    chunks = chunk_words("01_primos.md", "# Primos\n" + "p " * 50, size=20, overlap=5)
    assert chunks[0].title == "Primos" and chunks[0].id == "01_primos.md#0"


def test_secciones_de_lemas():
    text = "# Lemas\n\n## Infinitud de primos\nlean: `Nat.exists_infinite_primes`\nPara todo n hay un primo p ≥ n.\n\n## Otro\ntexto"
    chunks = chunk_sections("07_mathlib_lemas.md", text)
    assert len(chunks) == 2
    assert chunks[0].metadata["lean_name"] == "Nat.exists_infinite_primes"
    assert chunks[0].metadata["kind"] == "seccion"


LEMAS = """# 07

## 7.02 Divisibilidad

```lean
theorem Nat.gcd_dvd_left (m n : ℕ) : Nat.gcd m n ∣ m

theorem Nat.gcd_eq_gcd_ab (x y : ℕ) :
    (Nat.gcd x y : ℤ) = x * Nat.gcdA x y + y * Nat.gcdB x y
```

`Nat.gcd_eq_gcd_ab` es la identidad de Bézout.

Otro párrafo sin lemas.

### Ejercicios

1. Usa `Nat.gcd_dvd_left`.

## 8.01 Ejemplos

```lean
theorem suma_cero (n : ℕ) : n + 0 = n := rfl
```
"""


def test_un_chunk_por_lema_con_su_explicacion():
    chunks = chunk_sections("07.md", LEMAS)
    lemas = {c.metadata["lean_name"]: c for c in chunks if c.metadata["kind"] == "lema"}
    assert set(lemas) == {"Nat.gcd_dvd_left", "Nat.gcd_eq_gcd_ab"}  # el ejemplo con := no cuenta
    bezout = lemas["Nat.gcd_eq_gcd_ab"].text
    assert "Nat.gcdB x y" in bezout and "identidad de Bézout" in bezout
    assert "Otro párrafo" not in bezout and "Ejercicios" not in lemas["Nat.gcd_dvd_left"].text
    assert sum(c.metadata["kind"] == "seccion" for c in chunks) == 2


def test_crlf_no_pierde_los_lemas():
    """Con autocrlf de Git en Windows los apuntes llegan con CRLF: el chunking debe ver los lemas igual."""
    from app.rag.ingest import make_chunks, read_bytes
    texto = "# T\n\n## Sección\n\n```lean\ntheorem Nat.foo (n : ℕ) : n = n\n```\n\n`Nat.foo` dice algo.\n"
    crlf = read_bytes("07.md", texto.replace("\n", "\r\n").encode("utf-8"))
    kinds = [c.metadata["kind"] for c in make_chunks("07.md", crlf, "secciones")]
    assert kinds == ["seccion", "lema"]
