# Registro de ejecución

<!-- AUTO:INICIO -->
## Ejecución

| Campo | Valor |
|---|---|
| Fecha (UTC) | 2026-12-15 14:02:59 |
| Commit del código | 1b5bdab (sin cambios) |
| Python | 3.12.4 |
| Imágenes | perla-del-norte/api:0.3 (healthy), perla-del-norte/interfaz:0.1 (healthy) |

## Componentes

| Componente | Modo | Detalle |
|---|---|---|
| Interfaz web | real | contenedor perla-del-norte/interfaz |
| API | real | contenedor perla-del-norte/api |
| Recuperación | simulado | manual en memoria (cadena.py) |
| Datos de pedidos | simulado | PEDIDOS en logica.py |
| Modelo | respaldo | ModeloRespaldo, porque el modelo real no esta listo |

## Resultados

- Escenarios: 14 de 14 cumplidos (por la interfaz).
- Pruebas automáticas: 72 pasan, 0 fallan.
- Ajustes: 3 iteraciones, 2 conservadas (ver docs/bitacora_ajustes.md).

| Escenario | Categoría | Resultado |
|---|---|---|
| E-01 | frecuente | pasa |
| E-02 | frecuente | pasa |
| E-03 | variante | pasa |
| E-04 | variante | pasa |
| E-05 | variante | pasa |
| E-06 | variante | pasa |
| E-07 | compuesta | pasa |
| E-08 | fuera de alcance | pasa |
| E-09 | fuera de alcance | pasa |
| E-10 | sin mezcla | pasa |
| E-11 | error esperado | pasa |
| E-12 | error esperado | pasa |
| E-13 | control | pasa |
| E-14 | control | pasa |
<!-- AUTO:FIN -->

## Qué se observó

Las 14 respuestas llegaron por la interfaz y la API sin errores. Las preguntas de control y ubicación dependen de palabras clave exactas en los archivos Markdown (como `"queda"` en `horarios.md`), evitando términos ambiguos como `"donde"` o `"pedido"` que rompen los casos fuera de alcance.

## Qué no se probó

El modelo real ni la recuperación semántica: esta ejecución corrió con el componente de respaldo del modelo (`ModeloRespaldo`), porque el cliente de Gemini aún no está integrado, junto con búsqueda manual en memoria. Tampoco se probó concurrencia con varios usuarios a la vez.

## Siguiente paso

Integrar el cliente de Gemini, poner `CLIENTE_INTEGRADO` en `True` y volver a ejecutar sin `PERMITIR_RESPALDO` para retirar el componente de respaldo.
