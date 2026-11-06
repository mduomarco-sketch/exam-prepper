---
name: exam-prepper
description: Crea un dossier completo de preparación de examen (PDF visual en LaTeX a color, versión imprimible B/N de bajo tóner y hojas de práctica diaria sin soluciones) a partir de los apuntes, diapositivas, ejercicios y exámenes resueltos de una carpeta o proyecto. Úsala siempre que el usuario diga «empieza», «ExamPrepper», «prepárame el examen/parcial», «hazme un dossier», «quiero estudiar para el examen de X» o suba material de una asignatura con un examen próximo, aunque no nombre la skill. Entrevista al estudiante, analiza los exámenes reales, verifica cada solución y entrega un plan de estudio día a día.
---

# ExamPrepper

Convierte el material de una asignatura en el mejor dossier posible para **sacar buena
o muy buena nota en un examen concreto**. El centro de todo son los **exámenes reales**:
el temario explica, los exámenes deciden qué se estudia y cómo se escribe la respuesta.

**Entregables (por defecto los tres):**
1. **Dossier visual a color** (30–45 págs., LaTeX/XeLaTeX).
2. **Dossier imprimible B/N** de bajo consumo de tóner (versión aparte; el original no se toca).
3. **Hojas de práctica diaria** imprimibles, una por día del plan, **sin soluciones**.

## Disparador
Si el usuario solo dice **«empieza»** (o similar) en una carpeta o proyecto con material,
arranca el flujo completo sin pedir más explicaciones: inventario → análisis → entrevista →
construcción → verificación → entrega.

## Flujo de trabajo

### Fase 0 · Entorno
- Claude Code: el material está en el directorio de trabajo. claude.ai: archivos del proyecto
  (`/mnt/project`), subidas (`/mnt/user-data/uploads`) y conectores disponibles.
- Ejecuta `bash scripts/check_env.sh` (XeLaTeX, paquetes, guionización en español, fuentes,
  sympy, pdftoppm). Instala lo que falte si se puede; si no, sigue con los fallbacks.
- Trabaja en una carpeta de construcción propia (p. ej. `exam-prepper-build/`) y copia ahí
  `assets/preambulo_color.tex`, `assets/preambulo_bn.tex` y las plantillas.

### Fase 1 · Inventario y lectura completa
Lee **todo** el material con atención antes de preguntar nada.
Sigue `references/analisis_examenes.md`: clasifica archivos, extrae el texto, rasteriza lo que
no se lea bien, construye la radiografía de exámenes (problema-tipo × año con puntos, frases
literales repetidas, demostraciones pedidas, patrones, test), detecta erratas y material que no
entra, y agrupa el temario en bloques.

Al terminar, enseña al usuario un **resumen breve del análisis**: qué entra, cómo es el examen,
qué se repite cada año y qué erratas has encontrado. Esto le demuestra que has leído su material
y le sirve por sí solo.

### Fase 2 · Entrevista
Sigue `references/entrevista.md`: rondas cortas (≤ 3 preguntas, con botones si la herramienta
existe). Confirma lo que ya has deducido en vez de preguntarlo. Datos imprescindibles: examen y
temario, **fecha** (→ nº de días), **horas al día**, **puntos débiles**, nota objetivo y formatos.
Cierra con un resumen de lo que vas a construir y empieza.

Si el usuario prefiere aprender bloque a bloque en la conversación antes del dossier, usa
`references/modo_tutor.md`.

### Fase 3 · Construcción
- Estructura: `references/estructura_dossier.md` (orden fijo de secciones).
- Estilo de contenido y diseño: `references/estilo.md`.
- Plantilla: `assets/main_template.tex` con `preambulo_color.tex`. Define `\asignatura` y
  `\cabecera` antes del `\input`. Divide el dossier en varios `.tex` (intro, parte1, …, parte4)
  y escríbelo **por partes, compilando cada una** con `bash scripts/build.sh main.tex`.
- El **plan de estudio** reparte el temario en los días disponibles. Da más tiempo a los
  puntos débiles. Cada bloque del plan cita la sección (§), las demostraciones (D#), los
  ejercicios (E#), el test (T#) y los exámenes reales concretos. El penúltimo día es el
  simulacro; el último, solo formulario. Mantén la numeración coherente entre el plan, las
  secciones y las hojas diarias.
- **Ejercicios y simulacro** con el formato y los pesos de los exámenes reales. Incluye en el
  simulacro alguna variante que no haya salido aún.

### Fase 4 · Verificación (no te la saltes)
1. **Matemáticas:** verifica con sympy **cada** solución del dossier y de las hojas, sustituyendo
   en la ecuación o comprobando la identidad. Cualquier resultado que no puedas verificar,
   revísalo a mano dos veces.
2. **Compilación:** 0 errores y 0 overfull (`scripts/build.sh`). Problemas típicos y su
   solución en `references/latex_gotchas.md`.
3. **Revisión visual:** `python3 scripts/preview.py main.pdf preview` y mira las hojas de
   miniaturas. Busca portadas, diagramas, tablas desalineadas, títulos huérfanos y páginas
   medio vacías, y corrígelos.

### Fase 5 · Versiones imprimibles
- **B/N:** `python3 scripts/make_print_version.py <carpeta_color> <carpeta_bn>`, compila y
  comprueba con `scripts/preview.py <pdf> <dir> --ink-limit 0.12`. Ninguna página debe
  superar el límite; si alguna lo hace, aclara los rellenos que la causan.
- **Hojas diarias:** `assets/hojas_template.tex` (preámbulo B/N). Para cada día, copia los
  **enunciados literales** de los exámenes reales que tocan, los ejercicios del dossier
  (sin solución), el test del día y 1–2 ejercicios extra nuevos (verificados, pero sin
  solución escrita). Añade las casillas ☐ de las demostraciones y la tabla de
  autoevaluación. Genera el `.tex` con un script si el dossier ya tiene los enunciados, para
  no copiarlos a mano.

### Fase 6 · Entrega
- Copia los PDF a la carpeta de salida: `/mnt/user-data/outputs/` en claude.ai, y la carpeta
  del usuario en Claude Code. En claude.ai, preséntalos con `present_files`.
- Mensaje final breve: qué contiene cada archivo, el primer paso del plan para hoy, y la
  oferta de corregir sus ejercicios (foto o texto) con criterio de examen.
- No narres el proceso técnico. El usuario quiere saber qué tiene y qué hacer ahora.

## Principios
- **El examen manda.** Si algo nunca se pregunta, va reducido y marcado como «test».
- **La justificación puntúa.** Plantillas de respuesta con cada comprobación que piden las
  soluciones oficiales: hipótesis, casos excluidos, comprobaciones finales.
- **Razonamiento visible** y **todas las ecuaciones en LaTeX**, también en el chat.
- **Honestidad sobre el material.** Señala erratas solo después de verificarlas, y di
  cuándo un resultado oficial es correcto aunque haya una errata intermedia.
- **Respeta la notación del profesor** y avisa cuando dos fuentes usen convenios distintos.
- **No dupliques contenido:** las demostraciones viven en su sección y la teoría las referencia.
