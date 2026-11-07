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
