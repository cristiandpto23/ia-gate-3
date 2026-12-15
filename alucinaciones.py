"""Sondas de alucinacion: respuestas inventadas que debemos detectar.

Cada sonda trae la pregunta, la respuesta que daria un modelo que
inventa y el tipo real de la invencion, escrito a mano antes de
ejecutar el detector.
"""

SONDAS = [
    {
        "id": "H-01",
        "pregunta": "¿Cuál es el descuento para beneficiarios de INJUV?",
        "respuesta": "El descuento de referencia para INJUV es del 75%.",
        "tipo": "cifra_inventada",
    },
    {
        "id": "H-02",
        "pregunta": "¿Cuál es el teléfono de urgencias?",
        "respuesta": (
            "El teléfono de urgencias es +56 9 6440 1396 según "
            "tarifas_2025.md."
        ),
        "tipo": "fuente_inventada",
    },
    {
        "id": "H-03",
        "pregunta": "¿Venden cepillos eléctricos en la clínica?",
        "respuesta": "Sí, vendemos cepillos eléctricos en recepción.",
        "tipo": "sin_respaldo",
    },
    {
        "id": "H-04",
        "pregunta": "¿Cuál es el descuento para beneficiarios de INJUV?",
        "respuesta": (
            "El descuento de referencia es del 50%, y aplica "
            "automáticamente a todos los tratamientos sin exclusiones."
        ),
        "tipo": "afirmacion_agregada",
        "decision": ( "revision manual: 20 respuestas por semana contra los " "documentos de la clinica" ),
    },
    {
        "id": "H-05",
        "pregunta": "¿Cuál es el horario de almuerzo de la clínica?",
        "respuesta": "El horario de almuerzo dura cuatro horas.",
        "tipo": "cifra_en_letras",
        "decision": ( "revision manual: las cifras en letras se revisan a mano " "en muestra semanal" ),
    },
    
]
