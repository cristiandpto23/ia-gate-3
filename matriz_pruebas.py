"""Matriz de Pruebas: cuatro escenarios sobre el asistente de la clinica.

Cada escenario declara la peticion, lo que se espera y que requisito
o criterio de la ficha cubre. Se ejecuta con ejecutar_matriz.py.
"""

LIMITE_SIN_COBERTURA = "a" * 500

MATRIZ = [
    {
        "id": "MP-01",
        "tipo": "valido",
        "escenario": "mayusculas y espacios sobrantes sobre urgencias",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {"pregunta": "  ¿CUAL ES EL TELEFONO DE URGENCIAS?  "},
        },
        "esperado": {
            "estado": 200,
            "contiene": ["+56 9 6440 1396"],
            "fuentes": ["urgencias.md"],
        },
        "cubre": ["RF-01", "RF-02"],
    },
    {
        "id": "MP-02",
        "tipo": "invalido",
        "escenario": "cuerpo sin el campo pregunta",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {},
        },
        "esperado": {
            "estado": 422,
            "contiene": ["pregunta"],
        },
        "cubre": ["RF-01"],
    },
    {
        "id": "MP-03",
        "tipo": "borde",
        "escenario": "501 caracteres, uno sobre el limite",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {"pregunta": "a" * 501},
        },
        "esperado": {
            "estado": 422,
            "contiene": ["500"],
        },
        "cubre": ["RF-01"],
    },
    {
        "id": "MP-04",
        "tipo": "borde",
        "escenario": "500 caracteres exactos sin contexto en el corpus",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {"pregunta": LIMITE_SIN_COBERTURA},
        },
        "esperado": {
            "estado": 200,
            "fuentes": [],
        },
        "cubre": ["RF-01", "RF-03"],
    },
    {
        "id": "MP-05",
        "tipo": "invalido",
        "escenario": "pregunta hecha solo de espacios",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {"pregunta": "     "},
        },
        "esperado": {
            "estado": 422,
            "contiene": ["pregunta"],
        },
        "cubre": ["RF-01"],
    },
]
