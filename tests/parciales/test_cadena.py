from servicio.cadena import construir_prompt, ejecutar, recuperar

class ModeloEspia:
    """Guarda el prompt que recibe y devuelve una respuesta fija."""

    def __init__(self):
        self.prompts = []

    def generar(self, prompt):
        self.prompts.append(prompt)
        return "respuesta fija"

def test_recuperar_y_construir_prompt_se_entienden():
    pregunta = "¿Cuándo abren la clínica?"
    prompt = construir_prompt(pregunta, recuperar(pregunta))
    assert "lunes a viernes de 10:00 a 13:00" in prompt

def test_el_modelo_recibe_el_contexto_recuperado():
    espia = ModeloEspia()
    ejecutar("¿Qué hago ante una urgencia dental?", modelo=espia)
    assert "+56 9 6440 1396" in espia.prompts[0]

def test_cadena_completa_con_el_modelo_simulado():
    texto, fuentes = ejecutar("¿Cuándo abren la clínica?")
    assert "lunes a viernes de 10:00 a 13:00" in texto
    assert fuentes == ["horarios.md"]


def test_una_pregunta_compuesta_recibe_las_dos_respuestas():
    texto, fuentes = ejecutar("Cual es el horario de atencion y que medios de pago aceptan?")
    assert"10:00 a 13:00" in texto
    assert"efectivo" in texto