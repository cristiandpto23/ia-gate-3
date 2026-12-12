# Revisión del alcance

Revisor: Cristian (autorrevisión)
Fecha: 2026-12-12

- Hallazgo 1 (criterio 2): RF-01 mezcla dos acciones, RF-04 no delimita su exclusión frente al MVP, y RNF-01 y RNF-03 no especifican el conjunto de prueba ni las condiciones de equipo limpio.
  Decisión: aceptado. Cambio: Se reescribió RF-01 con una sola acción observable, se precisaron el conjunto de 10 consultas de RNF-01 y las condiciones de equipo limpio de RNF-03, y se delimitó el rol de RF-04 fuera de la ruta crítica del MVP.

- Hallazgo 2 (criterio 5): H1 no explicita la validación de entradas y H5 concentra pruebas, auditoría, documentación y defensa en un solo bloque de 6 horas sin subtareas claras.
  Decisión: aceptado. Cambio: Se incorporó la validación de entradas en H1 y se dividió la descripción de H5 en dos entregables internos (pruebas/auditoría y documentación/defensa), manteniendo intactas las 4 h de margen de imprevistos.

- Hallazgo 3 (criterio 4): Faltaba un criterio de aceptación para entradas inválidas (pregunta vacía o campo ausente) y una comprobación de citas en más de un documento del corpus.
  Decisión: aceptado. Cambio: Se agregaron CA-08 (RF-01, HTTP 422 ante dato inválido) y CA-09 (RF-02, citas verificables en tres documentos distintos) en la Sección 4, y se vincularon a los hitos correspondientes en la Sección 5.

- Acierto: La Sección 1 delimita el problema de negocio con precisión (equipo de recepción, 90 consultas semanales, ~9 h semanales estimadas y meta < 1 minuto), manteniendo las cifras como estimaciones y sin mencionar tecnología ni solución.
