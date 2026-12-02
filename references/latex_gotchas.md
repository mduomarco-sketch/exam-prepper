# Problemas técnicos conocidos (y su solución)

## Compilación y LaTeX

| Síntoma | Causa | Solución |
|---|---|---|
| `Undefined color 'NAVY'` | `\tableofcontents` pasa `\contentsname` a mayúsculas | No pongas `\color{…}` en `\contentsname` |
| Choque con `\tag` | amsmath ya define `\tag` | Las pastillas se llaman `\pill` |
| Celdas de tabla `p{}` con el texto bajado una línea | `\color` al inicio de una celda de párrafo | Usa `\leavevmode\color{…}` en **todas** las celdas de cabecera (también la 2.ª, 3.ª…) |
| Muchos `Overfull \hbox` en español | Faltan patrones de guionización | `apt-get install texlive-lang-spanish` (lo intenta `check_env.sh`); MiKTeX los instala solo |
| `\parte{…}` con «File ended while scanning» | `%` sin escapar en un argumento | Escribe `\%` |
| Texto de un paso que sale **fuera del margen izquierdo** en `procedimiento`, `pasos`, `enumerate` | `\item [texto]` o `\paso [texto]`: los corchetes se leen como etiqueta del ítem | Nunca empieces un `\item`/`\paso` con `[`; si hace falta, `\item{}[texto]` o usa «…» como marcador |
| `\portada` con decenas de «Extra }, or forgotten $» y «Undefined control sequence \node» | `\\[2pt]` dentro del título (nodo TikZ) | Usa `\\` simple (o `\par`) en los argumentos de `\portada` y `\parte` |
| La compilación **no termina nunca** (xelatex colgado minutos) | Camino TikZ `-|` o `|-` con un `node[pos=…]` en el codo (p. ej. en el `mapa`) | Usa `to[out=…,in=…]` o dos tramos rectos; compila siempre con `timeout 300 bash build.sh` |
| Mapa (`mapa`) desborda 150–200 pt | Nodos colocados con `below left=… of` en cascada | Coloca los nodos con coordenadas fijas `at (±4.3, y)`; 2 columnas + centro caben en el ancho |
| Diagrama $Q$–$q$ que «parece» bien pero no está en régimen | Valores dibujados a ojo | Calcula áreas y cortes antes de dibujar (área de $Q_m$ = $Q_r\cdot$periodo) |
| Tabla larga salta entera a la página siguiente y deja hueco | `tabularx` no se parte | `\clearpage` antes de la sección, reducir `\arraystretch`/`\small`, o partir la tabla |
| Huecos grandes entre palabras en columnas `X` | Justificación en columnas estrechas | El preámbulo redefine `\tabularxcolumn` con `\raggedright` |
| Diagramas TikZ con palabras partidas y `=` estirados | Nodos estrechos con justificación | `text width` mayor y `execute at begin node={\thickmuskip=5mu\medmuskip=4mu\hyphenpenalty=10000}`; fórmulas del pie del diagrama en `\mbox{}` |
| Leyenda de pgfplots tapando barras | Leyenda dentro del área | `legend style={at={(0.5,1.04)},anchor=south,legend columns=2}` |
| Etiquetas de barras solapadas en pgfplots | Números anchos | `font=\tiny`, `/pgf/number format/use comma`, `bar width` 10pt |
| **Portadillas/portada en blanco** en el PDF | `remember picture` necesita una pasada más | `build.sh` hace **3** pasadas; `preview.py` avisa de páginas en blanco |
| `Missing character: There is no ↔ / ★ / ≈ / ☐` | Latin Modern no tiene esos glifos (desaparecen sin error) | `$\leftrightarrow$`, `$\approx$`; ★ ☐ ✔ siempre dentro de `{\symb …}` |
| `There is no 𝜇 in font … Bold` | `\mathbf{… \mu m}` o `µ` en `\textbf` | Saca la unidad: `\mathbf{32{,}4}\ \mu\text{m}` |
| `Font "Latin Modern Math" not loadable` (MiKTeX) | Fuentes OTF no están en la caché de fontconfig | `fc-cache -f` (lo intenta `check_env.sh`) y recompila |
| Falta Poppins o DejaVu | Fuente no instalada | El preámbulo usa `\IfFontExistsTF`; en Windows los símbolos caen a **Segoe UI Symbol** |
| Fuente matemática distinta del texto | No hay Pagella Math | Mantén Latin Modern en texto y matemáticas (coherente) |
| Símbolos químicos en cursiva (Mn, Cr, Ni…) en fórmulas | Modo matemático | `\mathrm{Mn}`, `\mathrm{Cr+Mo+V}` |

## Maquetación (lo que se ve solo mirando las páginas)

| Síntoma | Solución |
|---|---|
| Título de sección solo al pie y su contenido en la página siguiente | El preámbulo mete `\Needspace{14\baselineskip}` en `\section`; en las hojas, `make_hojas.py` añade `\Needspace` antes de cada `\subsection*` |
| Ejercicio o solución partidos entre dos páginas | `ejer` y `sol` son `unbreakable` en el preámbulo |
| Pregunta de test separada de sus opciones, columnas con huecos | Macro `\tq` con `\parbox[t]` (ver `hojas_template.tex`) y `multicols` con `\raggedcolumns` |
| Fracciones en línea partidas o pegadas en cajas `demo` | Ecuación principal en `$$…$$` en su propia línea, no `\destaca` en medio del texto |
| Título de `demo` montado sobre la etiqueta de la derecha | Acorta el título (o la etiqueta) a ≈ 45 caracteres |
| Palabra partida en el título de una portadilla («unio-nes») | Corta tú la línea con `\\` en el argumento de `\parte` |
| Número romano gigante de portadilla que parece una barra | El preámbulo lo pone en `\rmfamily` (con serifas) |
| Etiqueta de día del plan desalineada con su texto | `\dia` con `baseline={([yshift=-1.1em]n.north)}` (ya en el preámbulo) |
| Formulario: fracciones de líneas consecutivas se tocan | Separa con `\\[2pt]`–`\\[4pt]`; usa `\begin{resumen}[before skip=4pt,top=3pt,bottom=3pt]{…}` para que quepa en 1 página |
| Checklist o última caja sola en una página | Compacta (`\footnotesize`, `itemsep=0pt`) o mueve contenido; nunca dejes una página con 3 líneas |
| Índice que ocupa 2 páginas | `\footnotesize` en vez de `\small` alrededor de `\tableofcontents` |

## Entorno y shell

| Síntoma | Solución |
|---|---|
| `pdftotext` saca `�` en vez de tildes | `pdftotext -enc UTF-8 -layout` |
| No hay `pdftoppm`/`pdfinfo` (Windows) | Usa PyMuPDF (`import pymupdf`); `preview.py`, `review_pages.py` y `build.sh` ya lo hacen |
| `python -I` no encuentra pymupdf/sympy | `-I` ignora el site-packages del usuario: quita `-I` para scripts tuyos sobre archivos del usuario |
| `sympy.solve` se cuelga (timeout) con exponenciales | Despeja en forma cerrada con `math` y **comprueba sustituyendo** con sympy (`verify` en `estilo.md`) |
| Sustituciones con `\` (LaTeX) destrozadas: `\t` → tabulador, `\e`, `\s`… | **Nunca** metas código LaTeX en `python - <<EOF`, `sed` o cadenas sin `r""`. Escribe el script con la herramienta de archivos (Write) usando `r"..."` y ejecútalo |
| `sed -i` con barras invertidas no aplica el cambio | Igual que arriba: Python con cadenas `r""` y `assert old in s` antes de reemplazar |
| Git Bash (Windows): `\\` dentro de un heredoc llega como `\` aunque sea `<<'EOF'` (`unicode error`, asserts que fallan) | Scripts **siempre** en archivo con la herramienta Write; nunca `python - <<EOF` con LaTeX o `\n` |
| Rutas largas en `\texttt{…}` dan overfull | `\nolinkurl{ruta_con_guiones_bajos}` (hyperref ya lo carga; sin escapar `_`) |
| Compilación «colgada» o que no termina; luego `Text line contains an invalid character ^^@` | Un xelatex/dvipdfmx de una compilación anterior sigue vivo (al cortar un comando, Windows no lo mata) y deja `.aux`/`.toc` corruptos o bloqueados (`Device or resource busy`). Mata los procesos (`Stop-Process` sobre xelatex y miktex-dvipdfmx), borra `main.aux/.toc/.out/.log` y recompila |
| Compilación con muchas imágenes PNG lenta | Normal (≈1–2 min por pasada con 50 figuras). Lanza `build.sh` con timeout amplio (600 s) y no lances otra compilación en paralelo |

## Figuras y gráficas

| Síntoma | Solución |
|---|---|
| Flechas de `\anotada` que no caen en la curva o en el valor | Calibra los ejes con `calib_grid.py` y calcula las coordenadas con un script (lineal o log); el origen de `\anotada` es abajo-izquierda: `y = 1 - py/H` |
| Estilo tikz `lect` y macro `\lect` | Pueden convivir (uno es estilo tikz y el otro comando), pero no definas `\lect` dentro de un `tikzpicture` |
| Tarjetas `ejer` con figura que desbordan la página (`Overfull \vbox … while \output is active`) | Son `unbreakable`: baja el alto de la figura (≈6 cm en hojas) o pon `\newpage` antes del bloque de lecturas |
| Figura de diagrama complejo (CCT) ilegible | ≥ 70 % del ancho de página; recorta escalas sobrantes (días, horas) antes de incluirla |
| Pie de figura pegado al texto de una minipage vecina | Añade `\vspace{6pt}` tras la minipage, o pon el pie en su propia línea a ancho completo |
| Diagrama tikz auxiliar (intervalos, ventanas) descolocado junto a una figura | Ponlo **debajo** de la figura (`\\[6pt]`) y no al lado con `\hfill` |

Compila siempre con `bash scripts/build.sh archivo.tex` (tres pasadas) y deja
**0 errores, 0 overfull y 0 «Missing character»** antes de entregar.
