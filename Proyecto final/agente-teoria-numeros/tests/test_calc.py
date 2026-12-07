from app.tools import calc


def test_inverso_y_potencia():
    assert calc.run("inverso_modular", {"a": 7, "m": 26}) == {"inverso": 15, "modulo": 26}
    assert calc.run("potencia_mod", {"a": 3, "e": 100, "m": 7})["resultado"] == 4


def test_sin_inverso_es_error_no_excepcion():
    assert "error" in calc.run("inverso_modular", {"a": 4, "m": 26})


def test_euclides_extendido():
    r = calc.run("euclides_extendido", {"a": 240, "b": 46})
    assert r["mcd"] == 2 and 240 * r["x"] + 46 * r["y"] == 2


def test_congruencia_y_tcr():
    assert calc.run("resolver_congruencia", {"a": 6, "b": 4, "m": 10})["soluciones"] == [4, 9]
    assert calc.run("resolver_congruencia", {"a": 6, "b": 3, "m": 10})["soluciones"] == []
    assert calc.run("tcr", {"residuos": [2, 3, 2], "modulos": [3, 5, 7]})["solucion"] == 23


def test_funciones_aritmeticas():
    assert calc.run("factorizar", {"n": 360})["texto"] == "2^3 · 3^2 · 5"
    assert calc.run("phi", {"n": 36})["phi"] == 12
    assert calc.run("orden", {"a": 2, "m": 7})["orden"] == 3
    assert calc.run("raiz_primitiva", {"n": 7})["raiz_primitiva"] == 3
    assert calc.run("legendre", {"a": 2, "p": 7})["legendre"] == 1


def test_contraejemplos():
    assert calc.run("buscar_contraejemplo", {"propiedad": "(n**3 - n) % 6 == 0"})["contraejemplo"] is None
    r = calc.run("buscar_contraejemplo", {"propiedad": "n % 2 == 0 or n < 2 or es_primo(n)", "hasta": 50})
    assert r["contraejemplo"] == 9


def test_evaluador_no_ejecuta_codigo():
    for malo in ["__import__('os').system('echo hola')", "n.__class__", "[x for x in range(9)]", "2**10**10"]:
        assert "error" in calc.run("buscar_contraejemplo", {"propiedad": malo, "hasta": 3})


def test_herramienta_desconocida():
    assert "error" in calc.run("borrar_todo", {})
