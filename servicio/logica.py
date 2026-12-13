# Base de conocimiento resumida de respaldo (para pruebas sin API / sin clave)
BASE_CLINICA = [
    {
        "fuente": "horarios.md",
        "palabras": ("horario", "hora", "almuerzo", "abren", "cierran", "dirección", "direccion", "ubicación", "ubicacion"),
        "texto": (
            "La atención regular es de lunes a viernes de 10:00 a 13:00 y de 15:00 a 19:00 horas "
            "(cerrado en horario de almuerzo de 13:00 a 15:00). Ubicación: Av. Bernardo O'Higgins 1932, "
            "depto. 201, Antofagasta."
        ),
    },
    {
        "fuente": "citas.md",
        "palabras": ("cita", "agendar", "hora", "evaluacion", "evaluación", "reprogramar", "cancelar"),
        "texto": (
            "Las citas se agendan al teléfono/WhatsApp +56 9 4066 4999 (lun-vie 10:00-13:00 y 15:00-19:00). "
            "La evaluación inicial para pacientes nuevos cuesta $10.000 CLP (gratis con convenio Mantos Blancos). "
            "Cambios y cancelaciones requieren al menos 24 horas de anticipación."
        ),
    },
    {
        "fuente": "urgencias.md",
        "palabras": ("urgencia", "dolor", "fractura", "absceso", "sangrado", "respirar", "tragar", "feriado", "fin de semana"),
        "texto": (
            "Las urgencias odontológicas fuera de horario, fines de semana y feriados se coordinan al "
            "+56 9 6440 1396. Ante síntomas graves como dificultad para respirar o tragar, o hemorragia "
            "incontrolable, acudir de inmediato a urgencias hospitalarias o llamar al SAMU 131."
        ),
    },
    {
        "fuente": "pagos_seguros.md",
        "palabras": ("pago", "tarjeta", "efectivo", "transferencia", "mantos blancos", "injuv", "convenio", "seguro", "boleta"),
        "texto": (
            "Aceptamos efectivo, débito, crédito (Transbank) y transferencia. Hay convenio con Mantos Blancos "
            "(evaluación inicial sin costo para trabajadores y familiares) y descuento INJUV del 50% sujeto a exclusiones."
        ),
    },
    {
        "fuente": "servicios.md",
        "palabras": ("servicio", "ortodoncia", "implante", "endodoncia", "blanqueamiento", "odontopediatria", "periodoncia", "protesis"),
        "texto": (
            "Ofrecemos odontología general, odontopediatría, ortodoncia, periodoncia, implantología, "
            "endodoncia, exodoncia, urgencias, blanqueamiento y prótesis dentales (sujetos a evaluación)."
        ),
    },
    {
        "fuente": "cuidados.md",
        "palabras": ("extracción", "extraccion", "limpieza", "cuidado", "anticoagulante", "sensibilidad"),
        "texto": (
            "Para extracción o limpieza dental, informa enfermedades, alergias y medicamentos al odontólogo "
            "y no suspendas tratamientos sin indicación. Ante sangrado abundante, fiebre o dolor intenso, contacta a la clínica."
        ),
    },
]

_pipeline = None

def _obtener_pipeline():
    """Inicialización perezosa: construye Chroma/Gemini solo la primera vez que se usa."""
    global _pipeline
    if _pipeline is None:
        # Aquí conectarás tu grafo/cadena real del Gate 2 (Chroma + filtro + Gemini)
        _pipeline = "listo"
    return _pipeline

def responder(pregunta: str) -> tuple[str, list[str]]:
    _obtener_pipeline()
    texto = pregunta.lower()
    for entrada in BASE_CLINICA:
        if any(palabra in texto for palabra in entrada["palabras"]):
            return entrada["texto"], [entrada["fuente"]]
    return "No encuentro esa información en los documentos de la clínica.", []
