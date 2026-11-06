# Problemas técnicos conocidos (y su solución)

| Síntoma | Causa | Solución |
|---|---|---|
| `Undefined color 'NAVY'` | `\tableofcontents` pasa `\contentsname` a mayúsculas | No pongas `\color{…}` en `\contentsname` |
| Choque con `\tag` | amsmath ya define `\tag` | Las pastillas se llaman `\pill` |
| Celdas de tabla `p{}` con el texto bajado una línea | `\color` al inicio de una celda de párrafo | Usa `\leavevmode\color{…}` en la especificación de columna y en celdas de cabecera |
| Muchos `Overfull \hbox` en español | Faltan patrones de guionización | `apt-get install texlive-lang-spanish` (lo intenta `check_env.sh`) |
| `\parte{…}` con «File ended while scanning» | `%` sin escapar en un argumento | Escribe `\%` |
| Tabla larga salta entera a la página siguiente y deja hueco | `tabularx` no se parte | `\clearpage` antes de la sección, reducir `\arraystretch`/`\small`, o partir la tabla |
| Diagramas TikZ con palabras partidas y `=` estirados | Nodos estrechos con justificación | `text width` mayor y `execute at begin node={\thickmuskip=5mu\medmuskip=4mu\hyphenpenalty=10000}` |
| Etiquetas de barras solapadas en pgfplots | Números anchos | `font=\tiny`, `/pgf/number format/use comma`, `bar width` 10pt |
| Falta Poppins o DejaVu | Fuente no instalada | El preámbulo usa `\IfFontExistsTF` y cae a Latin Modern |
| Fuente matemática distinta del texto | No hay Pagella Math | Mantén Latin Modern en texto y matemáticas (coherente) |
| Sección al final de página con el contenido en la siguiente | Bloque grande no divisible | `\clearpage` antes de Plan, Erratas, Simulacro y Soluciones |

Compila siempre con `bash scripts/build.sh archivo.tex` (dos pasadas para el índice) y deja
0 errores y 0 overfull antes de entregar.
