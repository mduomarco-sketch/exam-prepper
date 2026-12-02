# Estructura del dossier (orden fijo)

Usa `assets/main_template.tex`. Extensión orientativa: 30–45 páginas. Cada sección se
justifica por los exámenes: si algo no se pregunta nunca, va reducido y marcado «test».
Los criterios de `criterios_pedagogicos.md` mandan sobre esta tabla.

| # | Sección | Contenido |
|---|---------|-----------|
| 0 | Portada | `\portada{…}` con pastillas de bloques, «basado en», «incluye» y **cuenta atrás** de días |
| – | Índice | tocdepth 2, letra pequeña (cabe en una página) |
| 1 | **Radiografía del examen** | 2 cajas de formato (problemas / test con penalización) · frase literal de la cabecera del examen y por qué importa · **gráfico de barras** puntos por tema y año (pgfplots) · tabla P1…Pn con lo que piden siempre · **ranking ★** con frecuencia · caja de reparto del tiempo en el examen |
| 2 | **Cómo usar este dossier + plan** | `\clearpage` antes. Media página con el **método de estudio de esta asignatura** (C1). Plan con los días reales de estudio (C5): por día, lista ordenada de tareas con tiempo, ★ mínimo viable, sin franjas mañana/tarde/noche; días libres y colchón señalados; referencias exactas a §, E#, T#. Simulacro y, después, ficha de fallos. Último día: solo formulario. |
| I.. | **Partes de teoría** (una portadilla `\parte` por gran bloque) | Por bloque: definiciones (`defi`), teoremas (`teo`), **plantilla de respuesta** del problema tipo (`plantilla`), **«así cayó en el examen»** como **un** ejemplo resuelto por pasos numerados (una ecuación por línea, porqué de cada paso, figura) **o** enunciado + `\pistas` para intentarlo (`examen`), nunca solución en párrafo; **figura por concepto** en asignaturas visuales; **«Ahora tú»** (`ahoratu`) al final de cada bloque de 1–2 páginas; caja «parecen lo mismo y no lo son»; línea «para qué sirve»; trampas (`trampa`), trucos/comprobaciones (`truco`), tablas resumen, **diagramas de flujo TikZ** para decidir el método. Referencia las demostraciones del §Demos en vez de duplicarlas. |
| – | **Gráficas** (si el examen se resuelve con figuras; ver `graficas.md`) | **Integradas en su tema**, sin parte propia: caja de herramientas una vez (1 pág.) y cada ficha G# junto a la teoría que la usa. Contenido de referencia: 1) Caja de herramientas: 6 preguntas antes de leer, escala log dibujada, tabla de situaciones (entre curvas, al revés, varios ejes, bandas, ventana), **tabla de cadenas de gráficas** por tipo de problema, trampas. 2) Una `ficha` G# por tipo de gráfica, agrupadas por bloque: ejes y curvas, **figura del examen real con la lectura dibujada** (`\anotada`), intuición física con gráfico propio, pareja limpia/leída del boletín (`\dosfig`), trampas. 3) Ejercicios de lectura L# (`\lect`, ancho completo, figura limpia + «entro con / salgo con / lectura»), con soluciones en Soluciones. |
| III | **Demostraciones** | Tabla índice D1…Dn con etiqueta de dónde cayó. Cada una en `demo`, numerada, con el enunciado literal si salió en examen, pasos numerados y resultado en caja. «Cómo estudiarlas: tapa y reescribe». |
| | **Errores comunes** | Por bloque, en cajas: `\err{lo que se hace mal}{lo correcto}` (✘/✔). Al final, **tabla en blanco** «Tu tabla de errores» para rellenar. |
| | **Erratas** | `\clearpage` antes. Tabla Dónde · Qué pone · Qué es correcto. |
| IV | **Banco de ejercicios** | ~12 problemas con formato de examen (`ejer` con pastilla «formato P2 · 3 pt») + ~20 preguntas de test de 3 opciones en 2 columnas con casillas ☐. Indica también qué exámenes reales rehacer. |
| | **Simulacro** | `\clearpage`. Caja de cabecera tipo examen (duración, instrucciones literales). 3–4 problemas nuevos con el mismo formato y pesos; incluye alguna variación que no haya salido (p. ej. el otro factor integrante) para que no pille por sorpresa. |
| | **Soluciones** | `\clearpage`. Soluciones por pasos numerados (`sol`), con valores intermedios y «si te sale X, es que…»; respuestas del test explicando **por qué cada opción** es correcta o no; solución del simulacro y caja de autocorrección. |
| | **Formulario de última hora** | 2 columnas de `resumen` (separando «de memoria» de «se deduce») + caja **«No hagas / Recuerda»** + **checklist final** de ✔ para el día del examen. |

## Entregables (solo dos)
1. `Dossier_<examen>_<asignatura>.pdf` (color, para pantalla).
2. `Hojas_practica_diaria_<asignatura>.pdf` (`assets/hojas_template.tex`, B/N, imprimible):
   portadilla «cómo usar» + tabla de días; una hoja por día con cabecera (día, fecha, tema, horas,
   objetivo). Orden de cada hoja: A · con la teoría delante (1 ejercicio guiado) → B · de memoria
   (☐ ecuaciones, esquemas «dibuja tú», demos) → C · sin teoría: exámenes reales con **enunciado
   literal** y tiempo objetivo, lecturas de gráficas del día (`%%L`), ejercicios del dossier →
   D · test del día → R · repaso corto de otra asignatura (drill de test) → autoevaluación →
   **`\respuestas`** en página aparte (resultados, intermedios, «si te sale X…»). ★ en el mínimo
   viable. Ningún ejercicio depende de otro día. El día del simulacro incluye hora de inicio/fin,
   nota estimada y, al final, la **ficha de fallos** en blanco.

No hay versión B/N del dossier.
