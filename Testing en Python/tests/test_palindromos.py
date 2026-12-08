import unittest
from src.palindromos.funciones import esPalindromo

class TestEsPalindromo(unittest.TestCase):

    # Pruebas de palíndromos correctos.
    def test_palindromos(self):

        casos = [
            "Ana",
            "Oso",
            "Anita lava la tina",
            "Dábale arroz a la zorra el abad",
            "A mamá Roma le aviva el amor a mamá",
            "¿Acaso hubo búhos acá?",
            "reconocer"
        ]

        for frase in casos:
            with self.subTest(frase=frase):
                self.assertEqual(esPalindromo(frase), True)

    # Pruebas de frases que NO son palíndromas.
    def test_no_palindromos(self):

        casos = [
            "Hola mundo",
            "Python",
            "Esto no es un palindromo",
            "Casa"
        ]

        for frase in casos:
            with self.subTest(frase=frase):
                self.assertEqual(esPalindromo(frase), False)

    # Comprobar que ignora mayúsculas y minúsculas.
    def test_mayusculas_minusculas(self):

        self.assertEqual(
            esPalindromo("AnItA LaVa La TiNa"),
            True
        )

    # Comprobar que ignora tildes y diéresis.
    def test_tildes_y_dieresis(self):

        self.assertEqual(esPalindromo("ÁnA"), True)
        self.assertEqual(esPalindromo("A mamá Roma"), False)
        self.assertEqual(esPalindromo("año"), False)

    # Comprobar que ignora espacios y puntuación.
    def test_espacios_y_puntuacion(self):

        self.assertEqual(
            esPalindromo("¡Anita, lava la tina!"),
            True
        )

        self.assertEqual(
            esPalindromo("A man, a plan, a canal: Panama!"),
            True
        )

    # Comprobar cadenas vacías y espacios.
    def test_cadenas_vacias(self):

        self.assertEqual(esPalindromo(""), True)
        self.assertEqual(esPalindromo("   "), True)
        self.assertEqual(esPalindromo("..."), True)

    # Comprobar entradas que no son cadenas.
    def test_entradas_incorrectas(self):

        casos = [
            123,
            12.5,
            None,
            True,
            [],
            {},
            ("Ana",)
        ]

        for valor in casos:
            with self.subTest(valor=valor):
                with self.assertRaises(TypeError):
                    esPalindromo(valor)


if __name__ == "__main__":
    unittest.main()
