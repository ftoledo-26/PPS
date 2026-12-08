"""Programa principal: ejercicios 2 y 3 de la Unidad 1.

Ejecutar desde la raíz del proyecto:  python -m src.main
"""
from src.modulo1.funciones import estaEnLista, estaEnRango
from src.modulo2.clases import ConversorBinario


def ejercicio_binario():
    numero = input("Introduce un número binario: ").strip()
    conversor = ConversorBinario(numero)
    if conversor.es_valido():
        print(f"El número {numero} en decimal es: {conversor.a_decimal()}")
    else:
        print("Error: el valor introducido no es un número binario.")


def ejercicio_lista():
    lista = [1, 3, 5, 7, 9, 11, 13, 15]
    try:
        valor = int(input("Introduce un número entero: "))
    except ValueError:
        print("Error: debes introducir un número entero.")
        return
    print(f"Lista: {lista}")
    print(f"¿Está en el rango [1, 20]? {estaEnRango(valor, 1, 20)}")
    print(f"¿Está en la lista? {estaEnLista(valor, lista)}")


def main():
    print("1) Binario a decimal\n2) Rango y lista")
    opcion = input("Elige una opción: ").strip()
    if opcion == "1":
        ejercicio_binario()
    elif opcion == "2":
        ejercicio_lista()
    else:
        print("Opción no válida.")


if __name__ == "__main__":
    main()
