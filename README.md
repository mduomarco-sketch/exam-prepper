# exam-prepper

Skill de Claude para preparar exámenes de asignaturas de ingeniería como lo haría un alumno
brillante y estratégico: hace ingeniería inversa de los exámenes reales, valida un mapa de la
asignatura con el alumno y genera, por bloques y con control de calidad, un dossier en LaTeX
que sustituye a la clase y hojas de práctica diaria con sus respuestas, con todas las
soluciones verificadas. Si se pide, también un recap final y una versión B/N del dossier.

## Contenido

| Carpeta | Qué hay |
|---|---|
| `SKILL.md` | Flujo completo (fases 0–6) y principios |
| `references/` | Análisis de exámenes, entrevista, criterios pedagógicos (C0–C5), workflow por bloques (D1–D11), control de calidad, estructura del dossier, gráficas, estilo, gotchas de LaTeX, modo tutor |
| `assets/` | Preámbulos color/B/N, plantillas del dossier, hojas diarias, recap y síntesis |
| `scripts/` | Compilación, verificación (sympy + pint), hojas diarias, QA por bloque (`qa_bloque.py`) y global (`qa_checks.py`), `check_breaks.py`, figuras (`extract_figs.py`, `calib_grid.py`), versión B/N, revisión de páginas |
| `examples/` | Fichas de gráficas reales (Ciencia de Materiales II) como modelo de formato |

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
| `v5` | Fusión con la rama de Artemiy: criterios C0–C5 (el dossier sustituye a la clase), diseño → contratos → construcción por bloques con definición de terminado D1–D11, control de calidad con revisores independientes en dos niveles (estándar / completo, elegido en la entrevista), fichas de gráficas en su tema, respuestas al final de cada hoja diaria. Recap y dossier B/N pasan a ser opcionales (se preguntan en la entrevista). Conserva todo lo de v4.1 |

## Cómo trabajamos en este repo

- `main` solo cambia mediante **pull request** revisado por el otro.
- Las ramas personales se crean **desde `main` actualizado** (`git fetch && git switch -c mi-rama origin/main`);
  nunca a partir de una copia local antigua de la skill.
- Commits con el correo **no-reply** de GitHub (nunca la dirección personal).
- Cada versión que entra en `main` lleva su **tag** y su fila en la tabla de arriba.
