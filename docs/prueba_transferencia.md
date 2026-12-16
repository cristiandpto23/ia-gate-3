# Prueba de transferencia

Fecha: 2026-12-16
Lector: Autorrevision en frio en Windows 11 (sin par disponible)
Meta: llegar a la primera respuesta en 30 minutos o menos y sin preguntas.
Huella del registro: 1bd8ff53c66a

## Pasadas

| Pasada | Minutos | Preguntas al autor | Resultado |
|--------|---------|--------------------|-----------|
| 1 | 10 | 1 | no cumple |
| 2 | 2 | 0 | cumple |

## Observaciones

| ID | Pasada | Momento | Que paso | Causa | Arreglo | Estado |
|----|--------|---------|----------|-------|---------|--------|
| T-01 | 1 | usar la API | No quedaba claro que significa cada campo de /salud ni la diferencia entre modelo y modelo_activo. | documentacion | Tabla con el significado de los campos de /salud en docs/api.md. | resuelta |
| T-02 | 1 | usar la API | En PowerShell, curl y curl.exe con comillas simples fallaron al enviar JSON (422 JSON decode error). | entorno | Ejemplo en Python de una linea junto a cada curl en docs/api.md y nota en README.md. | resuelta |
| T-03 | 1 | hacer preguntas | Pregunto "What are the opening hours?" y el servicio no encontro respuesta (fuentes: []). | producto | Se declara como limitacion: la recuperacion solo reconoce palabras clave en espanol. | declarada |
