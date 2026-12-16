"""Ejemplos que ilustran la API. Se ejecutan al generar docs/api.md.

Cada ejemplo es una peticion real: la respuesta que aparece en la
documentacion es la que el servicio devuelve, no una que se escribio
a mano.
"""

EJEMPLOS = [
    {
        "id": "E-01",
        "titulo": "El servicio esta listo",
        "metodo": "GET",
        "ruta": "/salud",
    },
    {
        "id": "E-02",
        "titulo": "Una pregunta que el manual responde",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": "Cual es el horario de atencion?"},
    },
    {
        "id": "E-03",
        "titulo": "Una pregunta que el manual no cubre",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": "Reparan bicicletas?"},
    },
    {
        "id": "E-04",
        "titulo": "Falta el campo pregunta",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"question": "horario de atencion"},
    },
]
