# Matriz de Pruebas

Fecha: 2026-12-15
Huella de la matriz: 92dacfe82f0c
Escenarios: 5 de 5 cumplidos

| ID | Tipo | Escenario | Peticion | Esperado | Cubre | Resultado | Hallazgo |
|---|---|---|---|---|---|---|---|
| MP-01 | valido | mayusculas y espacios sobrantes sobre urgencias | `POST /consultas {"pregunta": "  ¿CUAL ES EL TELEFONO DE U...` | 200; contiene '+56 9 6440 1396'; fuentes ['urgencias.md'] | RF-01, RF-02 | PASA |  |
| MP-02 | invalido | cuerpo sin el campo pregunta | `POST /consultas {}` | 422; contiene 'pregunta' | RF-01 | PASA |  |
| MP-03 | borde | 501 caracteres, uno sobre el limite | `POST /consultas {"pregunta": "aaaaaaaaaaaaaaaaaaaaaaaaaaa...` | 422; contiene '500' | RF-01 | PASA |  |
| MP-04 | borde | 500 caracteres exactos sin contexto en el corpus | `POST /consultas {"pregunta": "aaaaaaaaaaaaaaaaaaaaaaaaaaa...` | 200; fuentes [] | RF-01, RF-03 | PASA |  |
| MP-05 | invalido | pregunta hecha solo de espacios | `POST /consultas {"pregunta": "     "}` | 422; contiene 'pregunta' | RF-01 | PASA |  |
