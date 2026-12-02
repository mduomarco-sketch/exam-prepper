---
name: exam-prepper
description: Crea un dossier de preparación de examen que sustituye a la clase (PDF visual en LaTeX a color) y unas hojas de práctica diaria imprimibles en B/N con las respuestas al final de cada hoja, a partir de los apuntes, diapositivas, ejercicios y exámenes resueltos de una carpeta o proyecto. Úsala siempre que el usuario diga «empieza», «ExamPrepper», «prepárame el examen/parcial», «hazme un dossier», «quiero estudiar para el examen de X» o suba material de una asignatura con un examen próximo, aunque no nombre la skill. Entrevista al estudiante, analiza los exámenes reales, verifica cada solución, pasa un control de calidad con revisores independientes y entrega un plan de estudio realista.
---

# ExamPrepper

Convierte el material de una asignatura en el mejor dossier posible para **sacar buena
o muy buena nota en un examen concreto**. El centro de todo son los **exámenes reales**:
el temario explica, los exámenes deciden qué se estudia y cómo se escribe la respuesta.

**Entregables (solo estos dos; nada más):**
1. **Dossier visual a color** (30–45 págs., LaTeX/XeLaTeX). Se lee en pantalla.
2. **Hojas de práctica diaria** en B/N, imprimibles, una por día del plan, **con las respuestas
   al final de cada hoja** (página aparte).

No generes versión B/N del dossier, recaps, guías de vídeos ni otros PDF salvo que el usuario
los pida expresamente: es gasto sin valor para él.

**Reglas que mandan sobre todo lo demás:**
- El dossier **sustituye a la clase**: quien no ha ido debe poder entenderlo y hacer los
  ejercicios sin preguntar a nadie. Lee `references/criterios_pedagogicos.md` **antes de
  diseñar** (método propio de la asignatura, respuestas fáciles de comprobar, visual, teoría
  con acciones, plan honesto).
- **Nada se entrega sin pasar el control de calidad** de `references/control_calidad.md`
  (pruebas automáticas + revisores independientes). Si no pasa, se corrige o se rehace.
- **Contenido completo desde cero. Nunca se omite ni se abrevia nada porque «ya se dio en clase»
  o «ya lo sabe».** Lo que el estudiante cree haber entendido no cuenta: con ideas a medias es
  fácil creer que se entiende y estar equivocado. Además el dossier **se comparte con
  compañeros**: se escribe para cualquiera del grupo que no haya ido a clase, sin «como ya
  sabes» ni alusiones a la situación personal del estudiante o a la conversación. El nivel que
  declare el estudiante solo decide dónde va más práctica y más avisos, nunca qué se quita.
  Si la explicación completa no cabe en el nº de páginas orientativo, crece el dossier; se
  recorta redundancia, no explicación.
- **Se construye por bloques con contrato y definición de «terminado» comprobable**
  (`references/workflow_bloques.md`, léelo antes de la Fase 2b): contrato de bloque → números →
  redacción → `scripts/qa_bloque.py` (D1–D9) → un revisor con lista cerrada (D10–D11) → como
  mucho 2 vueltas → siguiente bloque. Nunca se escribe el dossier entero para revisarlo al
  final, y cada paso tiene tope de tokens: si se alcanza sin cerrar, se para y se informa.
- Si en la carpeta hay `README.md`, `INSTRUCCIONES_DOSSIER.md` o un plan maestro del usuario,
  **mandan** sobre los valores por defecto de esta skill.

## Disparador
Si el usuario solo dice **«empieza»** (o similar) en una carpeta o proyecto con material,
arranca el flujo completo sin pedir más explicaciones: inventario → análisis → entrevista →
diseño → construcción → verificación → hojas → control de calidad → entrega.

## Flujo de trabajo

### Fase 0 · Entorno
- Claude Code: el material está en el directorio de trabajo. claude.ai: archivos del proyecto
  (`/mnt/project`), subidas (`/mnt/user-data/uploads`) y conectores disponibles.
- Ejecuta `bash scripts/check_env.sh` (XeLaTeX, paquetes, guionización en español, fuentes,
  sympy, PyMuPDF/pdftoppm). Instala lo que falte si se puede; si no, sigue con los fallbacks.
- **Si no hay LaTeX** (típico en Windows): pregúntalo en la **primera ronda de la entrevista**
  y, con el sí, lanza la instalación **en segundo plano** nada más tener la respuesta
  (`winget install --id MiKTeX.MiKTeX -e --silent --accept-package-agreements
  --accept-source-agreements --scope user`; tarda ~20 min). Mientras tanto escribe todo el
  `.tex` y verifica las soluciones. Al terminar: `initexmf --set-config-value=[MPM]AutoInstall=1`
  y `fc-cache -f`. `build.sh` ya busca MiKTeX en su ruta de usuario.
- **Windows sin poppler:** usa PyMuPDF (`import pymupdf`) para extraer texto (`page.get_text()`)
  y rasterizar (`page.get_pixmap(dpi=…)`). Con `pdftotext` usa siempre `-enc UTF-8`.
- **Ediciones con LaTeX dentro:** nunca uses `sed` ni `python - <<EOF` con cadenas que
  contengan `\` (se convierten en `\t`, `\e`… y rompen el archivo). Escribe el script en un
  archivo con la herramienta de escritura usando `r"..."` y `assert old in s` antes de cada
  sustitución. Ver `references/latex_gotchas.md` (sección «Entorno y shell»).
- Trabaja en una carpeta de construcción propia (p. ej. `exam-prepper-build/`) y copia ahí
  `assets/preambulo_color.tex`, `assets/preambulo_bn.tex` (lo usan las hojas), las plantillas,
  `scripts/build.sh` y `scripts/qa_checks.py`.

### Fase 1 · Inventario y lectura completa
Lee **todo** el material con atención antes de preguntar nada. Busca en la carpeta archivos
`Formato.txt` / notas del usuario: describen cómo es cada prueba (test, problemas, prácticas)
y mandan sobre tus suposiciones. Detecta duplicados (mismo md5) para no leerlos dos veces y
rasteriza los PDF escaneados (exámenes resueltos a mano) para leerlos como imagen.
Sigue `references/analisis_examenes.md`: clasifica archivos, extrae el texto, rasteriza lo que
no se lea bien, construye la radiografía de exámenes (problema-tipo × año con puntos, frases
literales repetidas, demostraciones pedidas, patrones, test), detecta erratas y material que no
entra, y agrupa el temario en bloques.

Anota también **qué gráficas** se usan en cada problema del examen y del boletín (tipo de figura,
qué se entra y qué se lee) y cuántos puntos dependen de leerlas: decide si hace falta el atlas
de gráficas (`references/graficas.md`). Contrasta las lecturas oficiales con la figura: a veces
la solución lee mal o el escaneo está deformado.

Al terminar, enseña al usuario un **resumen breve del análisis**: qué entra, cómo es el examen,
qué se repite cada año y qué erratas has encontrado. Esto le demuestra que has leído su material
y le sirve por sí solo.

### Fase 2 · Entrevista
Sigue `references/entrevista.md`: rondas cortas (≤ 3 preguntas, con botones si la herramienta
existe). Confirma lo que ya has deducido en vez de preguntarlo. Datos imprescindibles: examen y
temario, **fecha**, **cómo estudia de verdad** (cuántos días antes empieza, horas reales, qué
planes anteriores no cumplió), **otros exámenes cercanos**, **puntos débiles** y nota objetivo.
Cierra con un resumen de lo que vas a construir y empieza.
El nivel de partida se pregunta solo para repartir la práctica (qué necesita más ejercicios y
avisos); **no** para decidir qué teoría se incluye: se incluye toda.

Si el usuario prefiere aprender bloque a bloque en la conversación antes del dossier, usa
`references/modo_tutor.md`.

### Cómo se reparte el trabajo (coste y progreso)
- **De uno en uno.** Si hay varias asignaturas, se construye una cada vez y con un solo agente
  activo; nada de construcciones en paralelo (agotan el límite de uso del usuario).
- **El modelo principal planifica y controla**: diseño, corrección de los números (`verify.py`),
  decidir qué se cambia y revisar lo que le devuelven. El trabajo repetitivo (redactar
  soluciones según un guion, figuras TikZ a partir de una descripción, claves y «porqués»,
  regenerar hojas, compilar y arreglar LaTeX, mirar páginas renderizadas) se delega en
  subagentes **Opus 5.5 con esfuerzo medio** (`model: "opus"`, `effort: "medium"`), con encargos
  acotados: archivos exactos, qué cambiar, formato y cómo comprobarlo.
- Los revisores del control de calidad (T4–T7) se lanzan uno cada vez y dejan su informe
  completo en `exam-prepper-build/qa/`, para que quien corrige lo lea de ahí.
- **Progreso visible y objetivo.** `PROGRESO.txt` en la carpeta de la asignatura lo escribe
  `qa_bloque.py --progreso`: barra `[------------>       ] 60%` = objetivos D cerrados / totales,
  y tabla bloque × D1…D11. Solo avanza cuando el script o un revisor cierra un objetivo. La
  misma barra encabeza cada aviso al usuario.

### Fase 2b · Diseño (antes de escribir LaTeX)
Escribe `DISEÑO.md` en la carpeta de construcción, una página:
- **Método de estudio de esta asignatura** (criterio C1) y por qué.
- **Reparto de páginas y de ejercicios** según el peso de cada parte en la nota.
- **Lista de figuras** por capítulo (qué dibujo de pizarra, qué gráfica de examen, de dónde sale).
- **Lista de «Ahora tú»** y qué examen real se usa como ejemplo único resuelto en cada bloque.
- **Plan**: días reales, tarea principal de cada día, ★ mínimo viable, días libres y colchón.
Si el diseño no cumple los cinco criterios sobre el papel, el dossier tampoco los cumplirá.

### Fase 3 · Construcción
**Por bloques** (`references/workflow_bloques.md`): escribe `contratos/Bn.json` de cada bloque,
y no empieces un bloque hasta que el anterior tenga D1–D11 cerrados. Marca cada ejercicio con
`\ejid{ID}`, cada término nuevo con `\termino{}` y cada solución con `solucion` + `pasos`.
Reserva exámenes reales (no aparecen en el dossier) para la parte C de las hojas.

- Criterios: `references/criterios_pedagogicos.md` (obligatorios).
- Estructura: `references/estructura_dossier.md` (orden fijo de secciones).
- Estilo de contenido y diseño: `references/estilo.md`.
- Plantilla: `assets/main_template.tex` con `preambulo_color.tex`. Define `\asignatura` y
  `\cabecera` antes del `\input`. Divide el dossier en varios `.tex` (intro, parte1, …, parte4)
  y escríbelo **por partes, compilando cada una** con `bash scripts/build.sh main.tex`.
- El **plan de estudio** usa los días que el estudiante va a estudiar de verdad (criterio C5),
  no todos los que faltan. Cada día es una **lista ordenada de tareas con su tiempo** (sin
  franjas mañana/tarde/noche), con el ★ mínimo viable marcado. Cita la sección (§), los
  ejercicios (E#), el test (T#) y los exámenes reales concretos. Incluye días libres, un día de
  colchón, el simulacro y, después, una **ficha de fallos** del simulacro. Si hay un plan
  maestro para varias asignaturas, las fechas salen de ahí. Mantén la numeración coherente
  entre el plan, las secciones y las hojas diarias.
- **Teoría con acciones:** cada bloque de 1–2 páginas termina en una caja `ahoratu`. Los
  exámenes reales dentro de la teoría van como **un** ejemplo resuelto paso a paso (una ecuación
  por línea, el porqué de cada paso, figura) **o** como enunciado + `\pistas{}{}{}` para
  intentarlo; nunca como solución en párrafo.
- **Visual:** en asignaturas descriptivas o físicas, cada concepto principal lleva su figura
  (de las diapositivas con `extract_figs.py`, anotada, o propia en TikZ).
- **Ejercicios y simulacro** con el formato y los pesos de los exámenes reales. Incluye en el
  simulacro alguna variante que no haya salido aún.
- **Calcula primero, escribe después:** antes de redactar ejercicios nuevos, fija los datos y
  obtén todas las soluciones con un script `verify.py` en la carpeta de construcción. Así el
  texto se escribe ya con los números correctos.
- **Test:** usa siempre la macro `\tq{enunciado}{a}{b}{c}{d}` de `hojas_template.tex` (también
  en el banco del dossier) para que `make_hojas.py` copie las preguntas. Reparte las respuestas
  correctas entre a/b/c/d (comprueba la distribución antes de escribir la clave).
- **Gráficas:** si los exámenes se resuelven leyendo figuras (curvas de catálogo, diagramas CCT,
  ábacos…), el dossier **debe** enseñar a leerlas **dentro del tema donde se usan** (ficha G# junto
  a su teoría y su problema tipo), no en un atlas separado al final ni con decenas de ejemplos
  generados por script: 1 ficha por tipo de gráfica + 2–3 lecturas para hacer. No basta con dar
  el valor «leído» en el enunciado. Técnica en `references/graficas.md`:
  - extrae las figuras con `scripts/extract_figs.py` y recorta las del examen escaneado;
  - escribe una ficha por tipo de gráfica, con la figura del examen real y la lectura dibujada
    encima (`\anotada`, calibrando antes con `scripts/calib_grid.py`);
  - explica la intuición física de cada forma, con un gráfico propio si ayuda;
  - incluye una caja de herramientas (escala log, interpolar, cadenas de gráficas) y ejercicios
    de lectura con las figuras limpias del boletín (`\lect`);
  - lleva esas lecturas al plan y a las hojas diarias (`%%L`).

  Los `examples/atlas_graficas_ejemplo*.tex` sirven de modelo **de las fichas y macros**, no de
  la extensión ni de la colocación (aquel dossier salió con 44 páginas de atlas y fue el peor
  valorado).

  En los ejercicios de cálculo puedes seguir dando el valor leído, pero remite a la ficha G#.
- **Referencias cruzadas en las hojas:** las hojas son otro documento y no pueden usar `\ref`.
  Cuando cites «§N del dossier», saca N de `main.toc` con un script **después** de la última
  compilación del dossier (al añadir partes, todos los números cambian).
- Comprueba que los **recuentos** que escribes (portada, portadillas, «incluye») coinciden con
  lo que de verdad hay (nº de ejercicios, de preguntas de test, de páginas…).

### Fase 4 · Verificación (no te la saltes)
1. **Matemáticas:** verifica con sympy **cada** solución del dossier y de las hojas
   (ejemplos resueltos del examen real, erratas, banco, simulacro y extras) **sustituyendo el
   resultado escrito en la ecuación de origen**. Plantilla: `scripts/verify_template.py`
   (función `chk`, tolerancia 1 %). Ejecuta hasta `FALLOS: 0`; si algo falla, corrige el
   `.tex`, no el test. No uses `sympy.solve` con exponenciales (se cuelga): despeja en
   forma cerrada y comprueba sustituyendo.
2. **Compilación:** 0 errores, 0 overfull y **0 «Missing character»** (`scripts/build.sh`,
   3 pasadas). Problemas típicos y su solución en `references/latex_gotchas.md`.
3. **Revisión visual página a página (obligatoria, antes de entregar):**
   `python3 scripts/review_pages.py main.pdf rev` y **mira todos los pares** `rev/p01.png`,
   `p03.png`… (a 85 dpi se lee el texto; las miniaturas de `preview.py` no bastan para esto).
   En cada página comprueba:
   - **Contenido:** números y recuentos correctos y coherentes con el resto del dossier.
   - **Títulos:** que ninguno quede huérfano al pie de página.
   - **Fórmulas:** que no estén partidas ni se toquen entre líneas.
   - **Cajas y tablas:** cajas que no se monten entre sí, tablas sin huecos entre palabras,
     leyendas que no tapen datos.
   - **Página y portadillas:** que no haya páginas medio vacías ni con una sola caja suelta,
     y que las portadillas no salgan en blanco.

   Corrige, recompila y vuelve a mirar las páginas afectadas. Haz lo mismo con las hojas
   diarias.

### Fase 5 · Hojas de práctica diaria (B/N)
- **No hay versión B/N del dossier.** (`make_print_version.py` queda solo por si el usuario la
  pide expresamente.)
- **Hojas diarias:** escribe `hojas_src.tex` a partir de `assets/hojas_template.tex`
  (preámbulo B/N) y genera `hojas.tex` con
  `python3 scripts/make_hojas.py <tex_del_banco> hojas_src.tex hojas.tex`.
  Las líneas `%%E 1 2`, `%%T 1-8` y `%%PQ 1-4` copian del dossier los ejercicios, el test y las
  preguntas de prácticas, con la misma numeración (sus respuestas van en el bloque de respuestas del día). Para cada día escribe tú:
  - los **enunciados literales** de los exámenes reales y del boletín, con su tiempo objetivo;
  - 1–2 ejercicios extra nuevos, verificados en `verify.py`;
  - las casillas ☐ de lo que hay que escribir de memoria y la tabla de autoevaluación;
  - el **repaso corto** (drill de test de 20–30 min, de esta u otra asignatura si hay plan maestro);
  - **`\respuestas{n}{…}` al final de cada día**: resultado de cada apartado, valores
    intermedios clave, una línea de camino y «si te sale X, es que…» en los numéricos. Las
    respuestas de `%%E`/`%%T` no las copia el script: escríbelas tú desde `verify.py`.

  Cada hoja es **autónoma**: ningún ejercicio usa resultados de otro día. Ordena cada hoja como
  «con la teoría delante → de memoria → sin teoría» y marca el ★ mínimo viable. Sin franjas
  horarias.

  Si no hay fechas reales, deja `\rule{2.5cm}{0.4pt}` para que el alumno las escriba.

### Fase 5b · Control de calidad (puerta de entrega)
Sigue `references/control_calidad.md` al pie de la letra, con los dos PDF ya compilados:
1. `python scripts/qa_checks.py <carpeta> [--visual]` hasta `QA AUTOMÁTICO: OK` (revisa a mano
   los falsos positivos y anótalos; no los silencies cambiando el script).
2. Lanza **revisores independientes** (subagentes nuevos, sin tu contexto): T4 resolutor a
   ciegas, T5 estudiante novato, T6 fidelidad al examen, T7 crítica con rúbrica.
3. La revisión **por bloque** sigue `references/workflow_bloques.md` §4: lista cerrada, solo
   lo bloqueante obliga, vuelta 2 solo verifica, no hay vuelta 3 (si queda un bloqueante, se
   para y se dice al usuario). T6 (fidelidad) se pasa una vez, con el dossier completo.
4. Escribe `QA_INFORME.md` en la carpeta de construcción.
No entregues «lo primero que se ve medio bien»: un dossier sin informe de QA aprobado no existe.

### Fase 6 · Entrega
- Entrega **solo** el dossier a color y las hojas diarias. Copia los PDF a la carpeta de salida: `/mnt/user-data/outputs/` en claude.ai, y la carpeta
  del usuario en Claude Code. En claude.ai, preséntalos con `present_files`. Después de copiar,
  comprueba el nº de páginas de los archivos entregados (que sean la última versión).
- Avisa de los **límites honestos**: un solo examen real (sin estadística entre años),
  gráficas no reproducidas, prácticas sin documentación (explicadas con el proceso estándar)
  y erratas oficiales que cambian el resultado.
- Mensaje final breve: qué contiene cada archivo, el resultado del control de calidad en 3–5
  líneas (qué falló y se corrigió, qué límite queda), el primer paso del plan, y la oferta de
  corregir sus ejercicios (foto o texto) con criterio de examen.
- No narres el proceso técnico. El usuario quiere saber qué tiene y qué hacer ahora.

## Principios
- **Sustituye a la clase.** Si el estudiante tiene que abrir otra IA para entender una página
  o comprobar un ejercicio, el dossier ha fallado.
- **Enseñar entreteniendo, no hacer memorizar.** Figuras, ejemplos reales, órdenes de
  magnitud, y siempre algo que hacer después de leer.
- **El examen manda.** Si algo nunca se pregunta, va reducido y marcado como «test».
- **La justificación puntúa.** Plantillas de respuesta con cada comprobación que piden las
  soluciones oficiales: hipótesis, casos excluidos, comprobaciones finales.
- **Razonamiento visible** y **todas las ecuaciones en LaTeX**, también en el chat.
- **Honestidad sobre el material.** Señala erratas solo después de verificarlas, y di
  cuándo un resultado oficial es correcto aunque haya una errata intermedia.
- **Respeta la notación del profesor** y avisa cuando dos fuentes usen convenios distintos.
- **No dupliques contenido:** las demostraciones viven en su sección y la teoría las referencia.
