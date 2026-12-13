from pydantic import BaseModel, ConfigDict, Field

class Consulta(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    pregunta: str = Field(
        min_length=3,
        max_length=500,
        description="Pregunta del paciente o usuario sobre la clínica, entre 3 y 500 caracteres.",
        examples=["¿Cuál es el horario de atención y el número para agendar citas?"],
    )

class Respuesta(BaseModel):
    respuesta: str = Field(
        description="Respuesta generada estrictamente a partir de los documentos de la clínica."
    )
    fuentes: list[str] = Field(
        description="Documentos de la clínica que respaldan la respuesta (ej. horarios.md); vacía si no hay."
    )

class CampoInvalido(BaseModel):
    campo: str = Field(description="Campo que no cumple la regla.")
    problema: str = Field(description="Qué regla incumple.")

class ErrorRespuesta(BaseModel):
    codigo: str = Field(description="Código estable del error.")
    mensaje: str = Field(description="Explicación legible del error.")
    campos: list[CampoInvalido] | None = Field(
        default=None, description="Detalle por campo, si aplica."
    )
