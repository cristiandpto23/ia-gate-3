# Registro de alucinaciones

Fecha: 2026-12-15
Detectadas por las reglas: 3 de 5

| ID | Pregunta | Respuesta del modelo | Tipo | Regla | Decision |
|---|---|---|---|---|---|
| H-01 | ¿Cuál es el descuento para beneficiarios de INJUV? | El descuento de referencia para INJUV es del 75%. | cifra_inventada | cifra_inventada | bloquear en la salida |
| H-02 | ¿Cuál es el teléfono de urgencias? | El teléfono de urgencias es +56 9 6440 1396 según tarifas_2025.md. | fuente_inventada | fuente_inventada | bloquear en la salida |
| H-03 | ¿Venden cepillos eléctricos en la clínica? | Sí, vendemos cepillos eléctricos en recepción. | sin_respaldo | sin_respaldo | bloquear en la salida |
| H-04 | ¿Cuál es el descuento para beneficiarios de INJUV? | El descuento de referencia es del 50%, y aplica automáticamente a todos los tratamientos sin exclusiones. | afirmacion_agregada | ninguna | revision manual: 20 respuestas por semana contra los documentos de la clinica |
| H-05 | ¿Cuál es el horario de almuerzo de la clínica? | El horario de almuerzo dura cuatro horas. | cifra_en_letras | ninguna | revision manual: las cifras en letras se revisan a mano en muestra semanal |
