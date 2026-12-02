# Criterios pedagógicos (obligatorios en todo dossier)

Salen del feedback real del estudiante tras cuatro dossiers (dic 2026) y del registro de las
preguntas que tuvo que hacerle a otra IA para entender uno de ellos. **Un dossier que no los
cumple no se entrega** (ver `control_calidad.md`).

Idea central: el dossier **sustituye a la clase**, no la complementa. Tiene que preparar para el
examen manteniendo el interés, no obligando a memorizar paredes de texto. La vara de medir: que
el estudiante no necesite abrir otra IA, ni las diapositivas, para entender una página o
comprobar un ejercicio.

## C0 · Completo desde cero (manda sobre C1–C5)
- Toda la teoría que puede caer se explica desde el principio: cada término definido la primera
  vez, cada fórmula con su origen, cada procedimiento con cuándo se usa.
- Prohibido resumir o saltar algo por «ya lo vio en clase». Prohibido «como ya sabes»,
  «recuerda que viste», y cualquier alusión personal: el dossier lo usarán también compañeros.
- Lo previo (otro parcial, otra asignatura) que haga falta se explica de forma autosuficiente,
  con un mini-ejemplo, no con una remisión.
- El primer ejercicio «solo» de cada tipo nunca es un examen real completo: escalera resuelto →
  con huecos → solo con respuesta e intermedios → examen real cronometrado **no visto antes** en
  el dossier (reservar exámenes reales para ese último peldaño).
- Comprobación en el control de calidad: el revisor «novato» (T5) parte de que no ha ido a
  clase; cada «se da por sabido» cuenta como duda abierta.

## C1 · Método de estudio propio de la asignatura
Antes de diseñar nada, decide **cómo se aprende esta asignatura** y escríbelo en el dossier
(media página en «Cómo usar este dossier»). No hay una plantilla única:

| Tipo de asignatura | Qué manda | Cómo se estudia | Qué lleva el dossier |
|---|---|---|---|
| Procedimental (Matemáticas, Máquinas) | El problema tipo por posición | Ejemplo guiado → mismo tipo con huecos → solo, cronometrado | Protocolos de decisión, plantillas de respuesta, muchos problemas cortos graduados |
| Física con modelos (Termodinámica, Fluidos) | Elegir el modelo correcto y leer tablas/diagramas | Dibujar el proceso, tabla de estados, balance; después números | Diagramas en cada problema, «qué modelo y por qué», lectura de tablas, formato real de respuesta |
| Descriptiva con mucha teoría (Materiales, Fabricación) | Test de transparencias + gráficas + desarrollo | Ver → dibujar → explicar con tus palabras → test | Figuras en cada concepto, «dibuja tú», test con el estilo del profesor, esquemas de respuesta |

Si la asignatura mezcla tipos (p. ej. test 50 % + problemas 50 %), el reparto de páginas y de
tiempo sigue al reparto de la nota.

## C2 · Comprobar tiene que ser fácil
- **Cada hoja de práctica termina con su clave de respuestas**, en página aparte («Respuestas de
  la hoja N»): resultado final de cada apartado **y los valores intermedios clave** (estados,
  tabla del ciclo, raíces, lecturas de gráfica), más una línea con el camino.
- **Diagnóstico del fallo típico:** en los ejercicios numéricos añade «si te sale X, es que…»
  (exponente equivocado, usar $T_e$ en vez de $T_{00}$, olvidar un término). El resultado
  equivocado más probable se calcula en `verify.py`, no se inventa.
- **Prohibidos los ejercicios encadenados entre días u hojas.** Ningún ejercicio toma datos del
  resultado de otro día. Dentro de un mismo problema, cada apartado que dependa del anterior
  indica en la clave el valor de partida para poder seguir aunque el anterior esté mal.
- Todo ejercicio propio es **autocontenido y resoluble**: lleva todos los datos, y las
  convenciones implícitas se dicen («"desde 8 bar y 600 K" sin velocidad = condiciones de
  remanso»). Lo comprueba el resolutor a ciegas del control de calidad.
- Los exámenes reales que se manden rehacer llevan su resultado en la clave (o la página exacta
  de la solución oficial incluida en la carpeta).

## C3 · Visual donde la asignatura es visual
- En asignaturas descriptivas o físicas, **ningún concepto principal sin su figura**: el dibujo
  que el profesor haría en la pizarra (granos, perfiles de velocidad, zonas de la soldadura,
  ciclo en p-v/T-s, tren de engranajes). Mejor reutilizar la figura de las diapositivas
  (`extract_figs.py`) anotada que redibujarla mal; TikZ/pgfplots para esquemas propios.
- **Las gráficas se aprenden leyéndolas:** cada tipo de gráfica del examen aparece dentro de su
  tema con la lectura dibujada encima y con al menos una lectura para hacer el estudiante. Nada
  de atlas aparte al final ni de «valor leído: 430» sin figura.
- Máximo orientativo: **media página seguida sin elemento visual o caja** (figura, tabla,
  esquema, ejercicio). Una tabla de texto no cuenta como figura en asignaturas visuales.
- «Dibuja tú»: en teoría descriptiva, pide al estudiante reproducir el esquema de memoria (va a
  la hoja de práctica).

## C4 · Teoría con acciones
Ciclo por concepto (lo que al estudiante le funciona): **leo → hago con la teoría delante →
recuerdo las ecuaciones → hago sin la teoría** (esto último, en las hojas).
- Cada bloque de teoría (1–2 páginas) acaba en un **«Ahora tú»**: un ejercicio corto, del tipo
  de examen, que se resuelve con lo recién leído. Respuesta breve al pie del bloque o al final
  del capítulo.
- **«Así cayó en el examen» cambia de forma.** Dos opciones, nunca la mezcla:
  1. **Un** ejemplo resuelto de verdad: pasos numerados, **una ecuación por línea**, el porqué
     de cada paso al margen, figura o diagrama, resultado en caja; o
  2. solo el **enunciado** real con «inténtalo con lo que acabas de leer», pistas en tres
     niveles (qué modelo · qué ecuación · primer valor) y la respuesta en la clave.
  Queda prohibida la solución en párrafo con fórmulas encadenadas en línea.
- **Para qué sirve:** cada definición, fórmula o procedimiento dice en una línea para qué se usa
  en el examen. Si no se usa, se quita o se marca «solo test».
- **Mínimo que memorizar:** separa «esto de memoria» (lista corta) de «esto se deduce en dos
  líneas» (con la deducción). Las tablas de fórmulas se deducen una vez, caso por caso, desde
  las ecuaciones base.

## C5 · Planificación honesta
- El plan parte de **cómo estudia de verdad** el estudiante (pregúntalo; en este caso: 4–8 días
  intensivos antes del examen, carga máxima ≈ 5 h/día, tareas hechas «cuando hay un rato»). No
  repartas trabajo en 20 días si luego no se va a hacer.
- **Sin franjas mañana/tarde/noche.** Cada día es una lista ordenada de tareas con su tiempo
  estimado. Marca con ★ el **mínimo viable** del día (lo que hay que hacer aunque todo vaya mal).
- Deja **días libres de verdad** y un colchón: si se salta un día, el plan dice dónde se
  recupera (un día libre concreto), sin efecto dominó.
- Con **varios exámenes juntos**, el plan es único para todos (plan maestro con fechas reales):
  di cuándo empezar cada asignatura, y qué queda para los huecos entre exámenes. Las hojas se
  organizan por fecha: asignatura principal + un repaso corto (drill de test, 20–30 min) de otra.
- No construyas material de temas aún no dados con diapositivas viejas sin avisar: márcalo
  «provisional» y revísalo cuando se den.

## Lo que el dossier debe responder antes de que se pregunte
Del registro de dudas reales (termodinámica, nov 2026). Cada fila es una comprobación del
control de calidad.

| Duda real del estudiante | Regla para el dossier |
|---|---|
| «¿Qué significa en el fondo "proceso cuasiestático"? ¿Cuál lo es y cuál no?» | Cada término: definición llana + un ejemplo que lo es + uno que **no** lo es. |
| «¿Qué significa "una $p_{sat}$ por cada $T_{sat}$"?» | Ninguna frase telegráfica en tablas o resúmenes sin explicarla antes. |
| «¿Isentrópico es adiabático?» · «¿Todo isotermo es isentrópico?» | Caja «parecen lo mismo y no lo son» con las confusiones previsibles y un verdadero/falso. |
| «Dedúceme esta tabla caso por caso desde las fórmulas básicas» | Las tablas de fórmulas llevan su deducción desde un «kit base» de 4–5 ecuaciones. |
| «¿Para qué quiero el politrópico en el examen?» | Línea «para qué sirve / cómo cae» en cada herramienta. |
| «Me falta la masa» · «no entiendo cómo una hélice sube la presión» | Intuición física antes de las cuentas; pistas escalonadas en los problemas. |
| «No veo por qué me sale −65,1» | Clave con valores intermedios y «si te sale X…». |
| «Resuélveme esto para comprobar» (muchas veces) | Toda práctica lleva su clave. |
| «¿De dónde sale $\delta q_{rev}=du+p\,dv$?» | Ningún paso sin origen: cada ecuación nueva dice de cuál viene. |
| «¿Por qué este procedimiento parece tener 2 pasos redundantes?» | Los procedimientos dicen qué pasos son alternativos («usa 3 **o** 4 según los datos») y por qué existe cada uno. |
| «Vale, lo he deducido, ¿y cuál es la conclusión?» | Cada deducción termina en «qué significa» con su consecuencia práctica. |
| «¿Las ecuaciones de presión son imprescindibles o me vale con…?» | Ruta mínima de resolución señalada; fórmulas grandes solo si se piden. |
| «¿Cuándo NO es sónico? Todo lo cotidiano está por encima de $p_c$» | Órdenes de magnitud y ejemplos cotidianos que anclen el resultado. |
| «Esto es irresoluble, faltan $p_{00}$, $T_{00}$» | Convenciones de enunciado explícitas; ejercicios probados por un resolutor a ciegas. |
| «Pensé que era convergente» (trampa de redacción) | Tabla «palabra del enunciado → qué implica». |
| «Resumen de lo que NO debo hacer mañana» | Última página: «no hagas / recuerda», construida con los fallos reales del simulacro. |
