"""Clases de apoyo que reutilizan las funciones de modulo1."""
from src.modulo1.funciones import binarioADecimal, esBinario


class ConversorBinario:
    """Convierte cadenas binarias a decimal validando la entrada."""

    def __init__(self, cadena):
        self.cadena = cadena

    def es_valido(self):
        return esBinario(self.cadena)

    def a_decimal(self):
        return binarioADecimal(self.cadena)
