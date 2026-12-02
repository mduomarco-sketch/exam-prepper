# Control de calidad (puerta obligatoria antes de entregar)

> **Desde el 2 dic 2026 el control de calidad se pasa por bloques**, con la definición de
> terminado D1–D11 de `workflow_bloques.md` y `scripts/qa_bloque.py`. Las pruebas T1–T8 de abajo
> siguen describiendo *qué* se mira (D3 = T1, D9 = T2, D1–D8 = T3 ampliada, D11 = T4, D10 = T5
> con lista cerrada, T6 una vez al final, T8 al final). T7 (rúbrica) ya no es puerta: lo que
> medía está en D4–D8. Donde este archivo diga «3 vueltas» o «≤ 2 dudas por capítulo», manda
> `workflow_bloques.md` (2 vueltas; 0 bloqueantes).

Ningún dossier se entrega por «verse bien». Pasa **todas** las pruebas de abajo; lo que falla se
corrige o se rehace, y se vuelve a pasar la prueba fallida **y** las que dependan de ella.
El resultado se apunta en `QA_INFORME.md` dentro de la carpeta de construcción (no es un
entregable; al usuario se le resume en 3–5 líneas al entregar).

Regla de oro: **quien escribe no se aprueba a sí mismo.** Las pruebas T4–T7 las hace un revisor
independiente (subagente nuevo, sin el contexto de la construcción), al que se le dan solo los
PDF, la carpeta de material y este archivo, nunca tu opinión sobre el resultado.

## Pruebas automáticas (script)
`python scripts/qa_checks.py <carpeta_construcción>` → debe acabar en `QA AUTOMÁTICO: OK`.

| # | Prueba | Pasa si |
|---|---|---|
| T1 | Números | `verify.py` → `FALLOS: 0`, y cubre todos los E#, extras, simulacro y cada valor de las claves. |
| T2 | Compilación | 0 errores, 0 overfull, 0 «Missing character» en dossier y hojas. |
| T3 | Estructura (qa_checks) | a) cada hoja diaria tiene su bloque de respuestas; b) ninguna referencia a resultados de otro día/hoja; c) ningún párrafo > 110 palabras en teoría; d) ninguna cadena de > 3 igualdades en línea dentro de un párrafo; e) densidad visual: en asignaturas visuales ≥ 1 figura por cada 1,5 páginas de teoría; f) cada sección de teoría tiene su «Ahora tú»; g) no hay franjas «mañana/tarde/noche» en el plan ni en las hojas; h) dossier de 30–45 páginas (justifica por escrito si se sale). |

## Pruebas con revisor independiente

### T4 · Resolutor a ciegas (ejercicios)
Un subagente recibe **solo las hojas de práctica sin la clave** y el dossier. Resuelve cada
ejercicio propio (no los exámenes oficiales) y devuelve, por ejercicio: resultado, datos que
echó en falta, ambigüedades, y si necesitó algo que el dossier no explica.
**Pasa si:** todos son resolubles con los datos dados; sus resultados coinciden con la clave
(tolerancia 1 %); 0 ejercicios dependen de otro día. Cada discrepancia se investiga: o está mal
la clave, o el enunciado es ambiguo. Las dos cosas se corrigen.

### T5 · Estudiante novato (comprensión)
Un subagente hace de estudiante que **no ha ido a clase**. Lee el dossier por capítulos y anota
cada pregunta que tendría que hacerle a un profesor o a una IA: término sin definir, paso sin
origen, «¿para qué sirve esto?», figura que no se entiende, salto de dificultad, frase
telegráfica. Usa como guía la tabla «Lo que el dossier debe responder» de
`criterios_pedagogicos.md`.
**Pasa si:** quedan ≤ 2 preguntas abiertas por capítulo y ninguna bloquea un ejercicio. Cada
pregunta se resuelve **en el dossier** (no en el chat) y el capítulo se vuelve a pasar.

### T6 · Fidelidad al examen
El revisor compara con los exámenes reales y el README de la carpeta: formato de respuesta
(abierta, a–d con plantilla, test con penalización, pregunta de desarrollo), pesos, tipos de
problema por posición, estilo de las preguntas de test del profesor (longitud de las opciones,
«indique la falsa», distractores plausibles), notación.
**Pasa si:** el simulacro podría confundirse con un examen real; el reparto de páginas y de
ejercicios sigue al reparto de la nota (± 10 puntos porcentuales); todo tema que entra está
cubierto; nada del temario excluido ocupa espacio.

### T7 · Crítica con rúbrica
El revisor puntúa de 0 a 2 cada criterio y **cita la página** de cada fallo:

| Criterio | 0 | 2 |
|---|---|---|
| C1 Método propio de la asignatura | plantilla genérica | el diseño sigue a cómo se aprende y se examina esta asignatura |
| C2 Comprobar es fácil | claves ausentes o solo resultado final | clave por hoja con intermedios y «si te sale X…» |
| C3 Visual | paredes de texto | cada concepto con su figura; gráficas leídas en su tema |
| C4 Teoría con acciones | leer y memorizar | leo → hago → recuerdo; «Ahora tú» útil en cada bloque |
| C5 Plan honesto | calendario ideal | fechas reales, ★ mínimo viable, días libres, colchón |
| Claridad | hay que releer; jerga del proceso | se entiende a la primera; habla al estudiante |
| Interés | árido | ejemplos reales, órdenes de magnitud, se deja leer |

**Pasa si:** ningún criterio con 0 y total ≥ 11/14. Además el revisor nombra las **3 páginas más
flojas**; se rehacen aunque el total apruebe.

### T8 · Revisión visual página a página
La de siempre (`review_pages.py`, todas las páginas a 85 dpi) en dossier **y** hojas: títulos
huérfanos, fórmulas partidas, cajas solapadas, figuras ilegibles o sin anotar, páginas medio
vacías. En las hojas: que se lean impresas en B/N (figuras con contraste, sin fondos oscuros).

## Ciclo de corrección
1. Pasa T1–T3. Corrige hasta OK.
2. Lanza T4, T5, T6 y T7 **en paralelo** con revisores independientes.
3. Agrupa los fallos, corrige en los `.tex`, recompila, repite T1–T3.
4. Relanza solo las pruebas que fallaron, **con un revisor nuevo** (no el que ya vio la versión
   anterior). Máximo 3 vueltas; si a la tercera sigue sin pasar, el problema es de diseño:
   rehaz el capítulo o el dossier, o dile al usuario exactamente qué no se ha conseguido.
5. T8 al final, sobre los PDF que se van a entregar.

## Formato de `QA_INFORME.md`
```
# QA · <asignatura> · <fecha>
| Prueba | Vuelta 1 | Vuelta 2 | Estado |
| T1 números | 3 fallos | 0 | OK |
...
## Fallos encontrados y qué se cambió
- [T5 cap.2] «no se dice de dónde sale …» → añadida deducción en §2.3 (p. 14)
## Límites que quedan (se le dicen al usuario)
```
No escribas «OK» en una prueba que no has ejecutado. Si una prueba no se puede pasar (p. ej. no
hay exámenes reales para T6), se anota como «no aplicable: motivo» y se avisa en la entrega.
