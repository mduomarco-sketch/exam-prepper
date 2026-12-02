# exam-prepper

Skill de Claude para preparar exámenes de asignaturas de ingeniería como lo haría un alumno
brillante y estratégico: hace ingeniería inversa de los exámenes reales, valida un mapa de la
asignatura con el alumno y genera un dossier a medida en LaTeX (color y B/N), hojas de práctica
diaria y un recap final, con todas las soluciones verificadas.

## Contenido

| Carpeta | Qué hay |
|---|---|
| `SKILL.md` | Flujo completo (fases 0–6) y principios |
| `references/` | Análisis de exámenes, entrevista, estructura del dossier, estilo, gotchas de LaTeX, modo tutor |
| `assets/` | Preámbulos color/B/N, plantillas del dossier, hojas diarias, recap y síntesis |
| `scripts/` | Compilación, verificación (sympy + pint), hojas diarias, versión B/N, revisión de páginas y `check_breaks.py` |

## Instalación

- **Claude Code**: copia la carpeta en `~/.claude/skills/exam-prepper/`.
- **claude.ai**: comprime la carpeta (`exam-prepper/` en la raíz del zip) y súbela en
  Settings → Capabilities → Skills.

Requisitos: XeLaTeX (MiKTeX o TeX Live), Python 3 con `sympy`, `pint` y `PyMuPDF`.
`bash scripts/check_env.sh` comprueba el entorno.

## Versiones

| Tag | Cambios |
|---|---|
| `v1` | Versión inicial instalada |
| `v2` | Rutas locales, hojas diarias, revisión de páginas y plantilla de verificación |
| `v3` | Correcciones de la v2 |
| `v4` | «Alumno estratégico»: exámenes primero, síntesis y Mapa Mental, núcleo modular por arquetipo, recap final, verificación con unidades |
| `v4.1` | Nada partido entre páginas: cajas `unbreakable`, títulos protegidos y `check_breaks.py` |

## Rama `Artemiy-las-mejoras-aplicadas`

Versión de la skill tal como la usa Artemiy (dic 2026). **No es una fusión con `v4.1`**: parte de
una copia local anterior a la v4, así que no incluye el recap, la síntesis ni `check_breaks.py`.
Lo que añade:

- Salidas: solo dossier a color + hojas diarias en B/N con respuestas al final de cada hoja.
- `references/criterios_pedagogicos.md`: contenido completo desde cero (C0) y criterios C1–C5
  (método propio de la asignatura, comprobar fácil, visual, teoría con acciones, plan honesto).
- `references/workflow_bloques.md` + `scripts/qa_bloque.py`: construcción por bloques con
  contrato previo y definición de «terminado» comprobable (D1–D11), revisión con lista cerrada,
  topes de tokens y barra de progreso objetiva.
- `references/control_calidad.md` + `scripts/qa_checks.py`: puerta de calidad con revisores
  independientes.
- Reparto de trabajo: un agente cada vez; el modelo principal planifica y controla, lo
  repetitivo se delega.
- Plantillas: `ahoratu`, `\pistas`, `\respuestas`, `\termino`, `\ejid`, `pasos`/`solucion`.
- `references/graficas.md`, `scripts/extract_figs.py`, `scripts/calib_grid.py`, `examples/`.

Sin probar todavía en un bloque real: `qa_bloque.py` y las macros `pasos`/`solucion`.
