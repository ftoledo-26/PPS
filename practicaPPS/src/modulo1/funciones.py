"""Funciones de las prácticas de la Unidad 1 (binarios y listas)."""


def esBinario(strbinario):
    """Devuelve True si la cadena contiene únicamente 0 y 1 (y no está vacía)."""
    if not isinstance(strbinario, str) or len(strbinario) == 0:
        return False
    for caracter in strbinario:
        if caracter not in ("0", "1"):
            return False
    return True


def binarioADecimal(strbinario):
    """Convierte una cadena binaria válida a entero decimal."""
    if not esBinario(strbinario):
        raise ValueError("La cadena no es un número binario válido")
    return int(strbinario, 2)


def estaEnRango(valor, minimo, maximo):
    """Devuelve True si minimo <= valor <= maximo (límites incluidos)."""
    return minimo <= valor <= maximo


def estaEnLista(valor, lista):
    """Devuelve True si el valor se encuentra en la lista."""
    for elemento in lista:
        if elemento == valor:
            return True
    return False
