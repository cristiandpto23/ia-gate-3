"""Registro de la prueba de transferencia (autorrevision en frio).

Se ejecuta la comprobacion en Windows 11 siguiendo solo README.md y docs/api.md.
Aqui se anota lo que paso, no lo que se quiso decir.
"""

LECTOR = "Autorrevision en frio en Windows 11 (sin par disponible)"
META = {"minutos": 30, "preguntas": 0}
CAUSAS = ("documentacion", "entorno", "expectativa", "producto")
ESTADOS = ("resuelta", "declarada")

PASADAS = [
    {"numero": 1, "minutos": 10, "preguntas_al_autor": 1, "llego_a_respuesta": True},
    {"numero": 2, "minutos": 2, "preguntas_al_autor": 0, "llego_a_respuesta": True},
]

OBSERVACIONES = [
    {
        "id": "T-01",
        "pasada": 1,
        "momento": "usar la API",
        "que_paso": "No quedaba claro que significa cada campo de /salud ni la diferencia entre modelo y modelo_activo.",
        "pregunto": False,
        "causa": "documentacion",
        "arreglo": "Tabla con el significado de los campos de /salud en docs/api.md.",
        "verificacion": ("docs/api.md", "Campos de la respuesta"),
        "estado": "resuelta",
    },
    {
        "id": "T-02",
        "pasada": 1,
        "momento": "usar la API",
        "que_paso": "En PowerShell, curl y curl.exe con comillas simples fallaron al enviar JSON (422 JSON decode error).",
        "pregunto": True,
        "causa": "entorno",
        "arreglo": "Ejemplo en Python de una linea junto a cada curl en docs/api.md y nota en README.md.",
        "verificacion": ("docs/api.md", "En Windows PowerShell"),
        "estado": "resuelta",
    },
    {
        "id": "T-03",
        "pasada": 1,
        "momento": "hacer preguntas",
        "que_paso": 'Pregunto "What are the opening hours?" y el servicio no encontro respuesta (fuentes: []).',
        "pregunto": False,
        "causa": "producto",
        "arreglo": "Se declara como limitacion: la recuperacion solo reconoce palabras clave en espanol.",
        "ref": "LIM-01",
        "estado": "declarada",
    },
]
