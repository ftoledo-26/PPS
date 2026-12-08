# P.P.S. · Pruebas unitarias en Python: comprobador de palíndromos

Práctica de pruebas unitarias con `unittest` para la función `esPalindromo`,
que indica si una frase es palíndroma ignorando mayúsculas, tildes, diéresis,
espacios y signos de puntuación.

**Autor:** Francisco Manuel Toledo Pérez

## Estructura

```
pps_palindromos/
├── src/
│   ├── __init__.py
│   ├── main.py                 # programa interactivo
│   └── palindromos/
│       ├── __init__.py
│       └── funciones.py        # función esPalindromo
├── tests/
│   ├── __init__.py
│   └── test_palindromos.py     # pruebas con unittest
├── .gitignore
├── requirements.txt
└── README.md
```

## Preparación del entorno

```bash
python3 -m venv venv
source venv/bin/activate        # En Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Ejecución del programa

Desde la raíz del proyecto:

```bash
python -m src.main
```

## Ejecución de las pruebas

```bash
python -m unittest discover -s tests -t . -v
# o, opcionalmente, con pytest:
pytest -v
```

## Comportamiento de `esPalindromo`

| Entrada                          | Resultado         |
|----------------------------------|-------------------|
| `"Anita lava la tina"`           | `True`            |
| `"¿Acaso hubo búhos acá?"`       | `True`            |
| `"Hola mundo"`                   | `False`           |
| `""`, `"   "`, `"..."`           | `True`            |
| `123`, `None`, `[]`, ...         | `TypeError`       |
