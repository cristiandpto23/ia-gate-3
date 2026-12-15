import logging

from servicio import seguridad
from servicio.contratos import Fragmento, exigir
from servicio import fundamentacion, seguridad

BASE_CLINICA = [
    {
        "fuente": "horarios.md",
        "palabras": ("horario", "hora", "almuerzo", "abren", "cierran", "dirección", "direccion", "ubicación", "ubicacion", "queda"),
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

INSTRUCCION = "Responde usando todo el contexto. Si no alcanza, dilo."

SIN_INFORMACION = "No encuentro esa información en los documentos de la clínica."

def recuperar(pregunta: str) -> list[dict[str, str]]:
    """Devuelve los fragmentos de la clínica que sirven a la pregunta."""
    consulta = pregunta.lower()
    return [
        {"fuente": e["fuente"], "texto": e["texto"]}
        for e in BASE_CLINICA
        if any(palabra in consulta for palabra in e["palabras"])
    ]

def construir_prompt(pregunta, fragmentos):
    contexto = "\n".join(f"- {f['texto']}" for f in fragmentos)
    return (
        f"{INSTRUCCION}\n"
        f"Contexto:\n{contexto}\n"
        f"Pregunta: {pregunta}"
    )
    
class ModeloSimulado:
    """Hace de modelo sin red ni clave: usa la primera linea.""" 
    
    nombre = "simulado"
    
    def generar(self, prompt: str) -> str:
        instruccion, _, resto = prompt.partition("Contexto:\n")
        contexto, _, _ = resto.partition("\nPregunta:")
        lineas = [
            ln[2:] for ln in contexto.splitlines() if ln[:2] == "- "
        ]
        if not lineas:
            return SIN_INFORMACION
        if "todo el contexto" in instruccion:
            return " ".join(lineas)
        return lineas[0]

def empaquetar(texto: str, fragmentos: list[dict[str, str]]) -> tuple[str, list[str]]:
    """Devuelve el texto y los documentos, sin repetir."""
    fuentes = []
    for fragmento in fragmentos:
        if fragmento["fuente"] not in fuentes:
            fuentes.append(fragmento["fuente"])
    return texto, fuentes

def ejecutar(pregunta, modelo=None):
    modelo = modelo or ModeloSimulado()
    regla = seguridad.detectar_inyeccion(pregunta)
    if regla:
        logger.warning(
            "pregunta rechazada regla=%s longitud=%d",
            regla,
            len(pregunta),
        )
        return seguridad.RECHAZO, []
    fragmentos = recuperar(pregunta)
    exigir(list[Fragmento], fragmentos, "recuperar")
    fragmentos = sin_fragmentos_sospechosos(fragmentos)
    prompt = construir_prompt(pregunta, fragmentos)
    texto = modelo.generar(prompt)
    exigir(str, texto, "generar")
    texto = seguridad.limpiar_salida(texto, internos=[INSTRUCCION])
    problemas = fundamentacion.problemas_de_respaldo(
        texto, fragmentos, SIN_INFORMACION
    )
    if problemas:
        codigos = ",".join(codigo for codigo, _ in problemas)
        logger.warning("respuesta sin respaldo codigos=%s", codigos)
        return SIN_INFORMACION, []
    return empaquetar(texto, fragmentos)

logger = logging.getLogger("servicio")

def sin_fragmentos_sospechosos(fragmentos):
    """Descarta los fragmentos que traen ordenes como datos."""
    limpios = []
    for f in fragmentos:
        regla = seguridad.detectar_inyeccion(f["texto"])
        if regla:
            logger.warning("fragmento descartado regla=%s", regla)
        else:
            limpios.append(f)
    return limpios
