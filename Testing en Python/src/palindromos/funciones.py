import string
import unicodedata


def esPalindromo(cadena):
    """
    Comprueba si una cadena es palíndroma.

    Ignora espacios, puntuación, tildes, diéresis
    y diferencias entre mayúsculas y minúsculas.

    Args:
        cadena (str): Texto que se desea comprobar.

    Returns:
        bool: True si es palíndroma, False en caso contrario.

    Raises:
        TypeError: Si el argumento no es una cadena.
    """

    if not isinstance(cadena, str):
        raise TypeError("El argumento debe ser una cadena de texto")

    # Pasamos el texto a minúsculas.
    cadena = cadena.lower()

    # Descomponemos los caracteres Unicode para separar las tildes.
    cadena = unicodedata.normalize("NFD", cadena)

    # Eliminamos marcas diacríticas, espacios y puntuación.
    cadena_limpia = "".join(
        caracter for caracter in cadena
        if unicodedata.category(caracter) not in ("Mn", "Mc", "Me")
        and not caracter.isspace()
        and caracter not in string.punctuation
        and caracter not in "¡¿"
    )

    # Comparamos el texto con su versión invertida.
    return cadena_limpia == cadena_limpia[::-1]
