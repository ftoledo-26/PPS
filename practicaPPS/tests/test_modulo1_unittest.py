import unittest
from src.modulo1.funciones import (
    binarioADecimal,
    esBinario,
    estaEnLista,
    estaEnRango,
)


class TestEsBinario(unittest.TestCase):
    def test_binarios_validos(self):
        for cadena in ("1001", "0", "1", "000", "1111111"):
            with self.subTest(cadena=cadena):
                self.assertTrue(esBinario(cadena))

    def test_no_binarios(self):
        for cadena in ("Hola", "102", "12", "abc", "1 0", "10.1", "-101", "+1", "１０"):
            with self.subTest(cadena=cadena):
                self.assertFalse(esBinario(cadena))

    def test_cadena_vacia_y_espacios(self):
        self.assertFalse(esBinario(""))
        self.assertFalse(esBinario(" "))
        self.assertFalse(esBinario("1001\n"))

    def test_tipos_no_cadena(self):
        for valor in (None, 1001, 1.0, [], ["1", "0"], True):
            with self.subTest(valor=valor):
                self.assertFalse(esBinario(valor))


class TestBinarioADecimal(unittest.TestCase):
    def test_conversiones(self):
        self.assertEqual(binarioADecimal("1001"), 9)
        self.assertEqual(binarioADecimal("0"), 0)
        self.assertEqual(binarioADecimal("11111111"), 255)
        self.assertEqual(binarioADecimal("0001"), 1)

    def test_invalido_lanza_error(self):
        with self.assertRaises(ValueError):
            binarioADecimal("Hola")
        with self.assertRaises(ValueError):
            binarioADecimal("")


class TestEstaEnRango(unittest.TestCase):
    def test_dentro(self):
        self.assertTrue(estaEnRango(5, 1, 10))

    def test_limites_incluidos(self):
        self.assertTrue(estaEnRango(1, 1, 10))
        self.assertTrue(estaEnRango(10, 1, 10))

    def test_fuera(self):
        self.assertFalse(estaEnRango(0, 1, 10))
        self.assertFalse(estaEnRango(11, 1, 10))

    def test_negativos_y_decimales(self):
        self.assertTrue(estaEnRango(-3, -5, -1))
        self.assertTrue(estaEnRango(2.5, 2, 3))
        self.assertFalse(estaEnRango(3.0001, 2, 3))

    def test_rango_unitario(self):
        self.assertTrue(estaEnRango(4, 4, 4))
        self.assertFalse(estaEnRango(5, 4, 4))

    def test_rango_invertido(self):
        self.assertFalse(estaEnRango(5, 10, 1))

    def test_tipos_incompatibles(self):
        with self.assertRaises(TypeError):
            estaEnRango("a", 1, 10)
        with self.assertRaises(TypeError):
            estaEnRango(None, 1, 10)


class TestEstaEnLista(unittest.TestCase):
    def test_presente(self):
        self.assertTrue(estaEnLista(3, [1, 2, 3]))
        self.assertTrue(estaEnLista("a", ["a", "b"]))

    def test_ausente(self):
        self.assertFalse(estaEnLista(4, [1, 2, 3]))

    def test_lista_vacia(self):
        self.assertFalse(estaEnLista(1, []))

    def test_primero_ultimo_y_repetidos(self):
        self.assertTrue(estaEnLista(1, [1, 2, 3]))
        self.assertTrue(estaEnLista(3, [1, 2, 3]))
        self.assertTrue(estaEnLista(2, [2, 2, 2]))

    def test_tipos_distintos(self):
        self.assertFalse(estaEnLista("1", [1, 2, 3]))
        self.assertTrue(estaEnLista(None, [None]))

    def test_listas_anidadas(self):
        self.assertTrue(estaEnLista([1, 2], [[1, 2], [3]]))
        self.assertFalse(estaEnLista(1, [[1, 2], [3]]))

    def test_no_modifica_lista(self):
        lista = [1, 2, 3]
        estaEnLista(2, lista)
        self.assertEqual(lista, [1, 2, 3])

    def test_no_iterable(self):
        with self.assertRaises(TypeError):
            estaEnLista(1, 5)


if __name__ == "__main__":
    unittest.main()
