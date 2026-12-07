from app.tools import lean_check as lc

STATEMENT = "∀ n : ℤ, 6 ∣ n ^ 3 - n"


def test_rechaza_trampas_sin_llamar_a_lean():
    for proof in ["sorry", "admit", "native_decide", "exact absurd\n#eval IO.println 1", "set_option x true"]:
        r = lc.check(STATEMENT, proof)
        assert not r.ok and r.rejected


def test_rechaza_trampa_en_el_enunciado():
    assert lc.check("False := sorry\naxiom trampa : False\ntheorem t : True", "trivial").rejected


def test_archivo_fija_enunciado_e_indenta_la_prueba():
    code = lc.build_file(STATEMENT, "intro n\nomega")
    assert f"theorem objetivo : {STATEMENT} := by\n  intro n\n  omega" in code
    assert "open scoped Nat\n" in code  # para que `(p - 1)!` funcione (teorema de Wilson)
    assert code.rstrip().endswith("#print axioms objetivo")


def test_imports_solo_de_mathlib():
    assert "import Mathlib.Tactic\n" in lc.build_file(STATEMENT, "omega", imports=("Mathlib.Tactic",))
    assert lc.check(STATEMENT, "omega", imports=("Mathlib\n#eval 1",)).rejected
    assert lc.check(STATEMENT, "omega", imports=("Std",)).rejected


def test_juez_acepta_axiomas_estandar():
    out = "'objetivo' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
    assert lc.judge(out, 0).ok


def test_juez_rechaza_sorry_y_errores():
    assert not lc.judge("'objetivo' depends on axioms: [propext, sorryAx]\n", 0).ok
    out = "tmp/x.lean:4:2: error: unsolved goals\n⊢ False\n"
    r = lc.judge(out, 1)
    assert not r.ok and r.errors[0].startswith("tmp/x.lean:4:2: error")
