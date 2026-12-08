import pytest
from src.modulo1.funciones import (
    binarioADecimal,
    esBinario,
    estaEnLista,
    estaEnRango,
)


# ---------- esBinario ----------
@pytest.mark.parametrize("cadena", ["1001", "0", "1", "000", "1111111"])
def test_esBinario_validos(cadena):
    assert esBinario(cadena) is True


@pytest.mark.parametrize(
    "cadena", ["Hola", "102", "12", "abc", "1 0", "10.1", "-101", "+1", "１０", "", " ", "1001\n"]
)
def test_esBinario_invalidos(cadena):
    assert esBinario(cadena) is False


@pytest.mark.parametrize("valor", [None, 1001, 1.0, [], ["1", "0"], True])
def test_esBinario_tipos_no_cadena(valor):
    assert esBinario(valor) is False


# ---------- binarioADecimal ----------
@pytest.mark.parametrize(
    "cadena, esperado", [("1001", 9), ("0", 0), ("11111111", 255), ("0001", 1)]
)
def test_binarioADecimal(cadena, esperado):
    assert binarioADecimal(cadena) == esperado


@pytest.mark.parametrize("cadena", ["Hola", ""])
def test_binarioADecimal_invalido(cadena):
    with pytest.raises(ValueError):
        binarioADecimal(cadena)


# ---------- estaEnRango ----------
@pytest.mark.parametrize(
    "valor, minimo, maximo, esperado",
    [
        (5, 1, 10, True),
        (1, 1, 10, True),
        (10, 1, 10, True),
        (0, 1, 10, False),
        (11, 1, 10, False),
        (-3, -5, -1, True),
        (2.5, 2, 3, True),
        (3.0001, 2, 3, False),
        (4, 4, 4, True),
        (5, 4, 4, False),
        (5, 10, 1, False),
    ],
)
def test_estaEnRango(valor, minimo, maximo, esperado):
    assert estaEnRango(valor, minimo, maximo) is esperado


@pytest.mark.parametrize("valor", ["a", None])
def test_estaEnRango_tipos_incompatibles(valor):
    with pytest.raises(TypeError):
        estaEnRango(valor, 1, 10)


# ---------- estaEnLista ----------
@pytest.mark.parametrize(
    "valor, lista, esperado",
    [
        (3, [1, 2, 3], True),
        (1, [1, 2, 3], True),
        ("a", ["a", "b"], True),
        (2, [2, 2, 2], True),
        (4, [1, 2, 3], False),
        (1, [], False),
        ("1", [1, 2, 3], False),
        (None, [None], True),
        ([1, 2], [[1, 2], [3]], True),
        (1, [[1, 2], [3]], False),
    ],
)
def test_estaEnLista(valor, lista, esperado):
    assert estaEnLista(valor, lista) is esperado


def test_estaEnLista_no_modifica_lista():
    lista = [1, 2, 3]
    estaEnLista(2, lista)
    assert lista == [1, 2, 3]


def test_estaEnLista_no_iterable():
    with pytest.raises(TypeError):
        estaEnLista(1, 5)
