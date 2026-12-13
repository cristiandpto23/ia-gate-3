from pydantic import BaseModel, Field

class Consulta(BaseModel):
    pregunta: str = Field(
        description="Pregunta del paciente o usuario sobre la clínica, en lenguaje natural.",
        examples=["¿Cuál es el horario de atención y el número para agendar citas?"],
    )

class Respuesta(BaseModel):
    respuesta: str = Field(
        description="Respuesta generada estrictamente a partir de los documentos de la clínica."
    )
    fuentes: list[str] = Field(
        description="Documentos de la clínica que respaldan la respuesta (ej. horarios.md); vacía si no hay."
    )
