# Bitácora de ajustes

| Iteración | Qué falló | Palanca | Cambio | Antes | Después | Decisión |
|---|---|---|---|---|---|---|
| 1 | E-07 (pregunta compuesta) | Instrucción del prompt | `INSTRUCCION` pide usar todo el contexto y `ModeloSimulado` une todas las líneas | 11 de 12 | 12 de 12 | Se mantiene |
| 2 | E-09 (fuera de alcance) | Palabras clave | Agregar `"pedido"` a `pagos_seguros.md` para responder la consulta; rompió E-09 devolviendo esa fuente en vez de admitir que no sabe | 12 de 12 | 11 de 12 | Descartar (se revirtió) |
| 3 | E-14 (control: ubicación sin decir dirección) | Palabras clave | Agregar \`"queda"\` a \`horarios.md\` (sin usar \`"donde"\` para no romper E-09) | 13 de 14 | 14 de 14 | Se mantiene |
