from src.palindromos.funciones import esPalindromo


def main():
    """Ejecuta el programa hasta que el usuario escriba salir."""

    while True:
        frase = input(
            "Introduce una frase (o escribe 'salir' para terminar): "
        )

        if frase.strip().lower() == "salir":
            print("Programa finalizado.")
            break

        if esPalindromo(frase):
            print("La frase es palíndroma.")
        else:
            print("La frase no es palíndroma.")


if __name__ == "__main__":
    main()
