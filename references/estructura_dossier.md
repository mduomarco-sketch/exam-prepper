# Estructura del dossier (orden fijo)

Usa `assets/main_template.tex`. Extensión orientativa: 30–45 páginas. Cada sección se
justifica por los exámenes: si algo no se pregunta nunca, va reducido y marcado «test».

| # | Sección | Contenido |
|---|---------|-----------|
| 0 | Portada | `\portada{…}` con pastillas de bloques, «basado en», «incluye» y **cuenta atrás** de días |
| – | Índice | tocdepth 2, letra pequeña (cabe en una página) |
| 1 | **Radiografía del examen** | 2 cajas de formato (problemas / test con penalización) · frase literal de la cabecera del examen y por qué importa · **gráfico de barras** puntos por tema y año (pgfplots) · tabla P1…Pn con lo que piden siempre · **ranking ★** con frecuencia · caja de reparto del tiempo en el examen |
| 2 | **Plan de estudio** | `\clearpage` antes. Método (teoría activa, práctica cronometrada, repaso espaciado). Tabla día a día con bloques mañana/tarde/noche y horas, referencias exactas a §, demostraciones D#, ejercicios E#, test T#. Más peso a los puntos débiles (`\pill[coral]{punto débil}`). Penúltimo día: simulacro. Último: solo formulario. Mañana del examen: 20 min de formulario. |
| I.. | **Partes de teoría** (una portadilla `\parte` por gran bloque) | Por bloque: definiciones (`defi`), teoremas (`teo`), **plantilla de respuesta** del problema tipo (`plantilla`), **«así cayó en el examen»** con la resolución modelo completa de un examen real (`examen`), trampas (`trampa`), trucos/comprobaciones (`truco`), tablas resumen, **diagramas de flujo TikZ** para decidir el método. Referencia las demostraciones del §Demos en vez de duplicarlas. |
| III | **Demostraciones** | Tabla índice D1…Dn con etiqueta de dónde cayó. Cada una en `demo`, numerada, con el enunciado literal si salió en examen, pasos numerados y resultado en caja. «Cómo estudiarlas: tapa y reescribe». |
| | **Errores comunes** | Por bloque, en cajas: `\err{lo que se hace mal}{lo correcto}` (✘/✔). Al final, **tabla en blanco** «Tu tabla de errores» para rellenar. |
| | **Erratas** | `\clearpage` antes. Tabla Dónde · Qué pone · Qué es correcto. |
| IV | **Banco de ejercicios** | ~12 problemas con formato de examen (`ejer` con pastilla «formato P2 · 3 pt») + ~20 preguntas de test de **4 opciones** (`\tq`, una por línea) en 2 columnas con casillas ☐. Indica también qué exámenes reales rehacer. |
| | **Simulacro** | `\clearpage`. Caja de cabecera tipo examen (duración, instrucciones literales). 3–4 problemas nuevos con el mismo formato y pesos; incluye alguna variación que no haya salido (p. ej. el otro factor integrante) para que no pille por sorpresa. |
| | **Soluciones** | `\clearpage`. Soluciones completas con justificaciones (`sol`), respuestas del test con una línea de por qué, solución del simulacro y caja de autocorrección («resta la mitad si falta la justificación…»). |
| | **Formulario de última hora** | 2 columnas de `resumen` + **checklist final** de ✔ para el día del examen. Cierre con frase de ánimo. |

## Entregables
1. `Dossier_<examen>_<asignatura>.pdf` (color).
2. `Dossier_<…>_IMPRIMIBLE_BN.pdf` (`scripts/make_print_version.py`, tinta ≤ 12 %/página).
3. `Hojas_practica_diaria_<asignatura>.pdf` (`assets/hojas_template.tex`, B/N, **sin soluciones**):
   portadilla «cómo usar» + tabla de días; una hoja por día con cabecera (día, fecha, tema, horas,
   objetivo), A · de memoria (demos con ☐), B · exámenes reales con **enunciado literal** y tiempo
   objetivo, C · ejercicios del dossier, D · test del día, E · extra opcional (ejercicios nuevos
   verificados, numerados X1, X2…), tabla de autoevaluación. El día del simulacro incluye hora de
   inicio/fin y nota estimada. **Última página: clave de los extra** (`\clavextra`, resultado final de
   cada X#), para que el alumno pueda comprobarlos.
