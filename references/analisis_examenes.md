# Fase 1 · Ingeniería inversa de los exámenes

Piensa como el **alumno brillante y estratégico**: no resume el temario de principio a fin.
Primero averigua **qué premia el examen**, después entiende **la historia de la asignatura**
(qué problema resuelve cada tema y cómo se encadenan) y, solo entonces, decide qué estudiar
y cómo presentarlo. El temario explica; los exámenes deciden.

## 0. Orden obligatorio
1. **Exámenes reales** (resueltos o no), modelos, tests y `Formato.txt`/notas del usuario.
2. Soluciones oficiales y boletines resueltos (cómo se escribe la respuesta que puntúa).
3. Diapositivas y apuntes, **leídos para responder a las preguntas de los pasos 1–2**, no
   para resumirlos de principio a fin.

Si no hay ningún examen real, dilo en el Mapa Mental y usa en su lugar boletines,
objetivos de la guía docente y los ejercicios resueltos en clase; marca la Síntesis como
«sin exámenes: inferida».

## 1. Inventario
- Lista los archivos, extrae el texto (`pdftotext -enc UTF-8 -layout` o PyMuPDF) y clasifícalos:
  exámenes · soluciones · tests · boletines · diapositivas · apuntes · formulario ·
  material de otra titulación/año. Detecta duplicados (md5) y rasteriza los escaneados.
- Señala lo que **no entra** (otra titulación, otro parcial) y confírmalo en la entrevista.

## 2. Radiografía de los exámenes
Para cada examen: fecha, duración, nº de problemas, puntos por apartado, **enunciado literal**.
- **Tabla problema-tipo × año** con puntos (gráfico de barras de la Radiografía).
- **Frases literales que se repiten** («justificando todos los pasos», «dibuja el DSL»,
  «indica las hipótesis»): marcan lo que se puntúa → van a las plantillas y procedimientos.
- **Patrones de datos y de resultado** (siempre cuadrilátero articulado; siempre tobera
  adiabática; el factor integrante fue $1/x$ los 3 años; el dato «leído» siempre es la dureza).
- **Ranking** de frecuencia real («3/3 parciales», «solo test»).
- **Test**: temas, trampas recurrentes, penalización.

## 3. La lógica subyacente: ¿qué tipo de asignatura es cada bloque?
Clasifica **cada bloque** (no la asignatura entera: una misma asignatura mezcla tipos).
Pregúntate qué hace realmente el alumno en el examen:

| Arquetipo | Señales en el examen | Lo que hay que dominar | Módulos del dossier |
|---|---|---|---|
| **Teórico-demostrativo** | «demuestra», «enuncia y prueba», teoremas con nombre | Cadena lógica, hipótesis exactas | `defi`, `teo`, `demo` |
| **Modelado físico / balances** | sistema + datos de estado, «calcula el trabajo/calor/rendimiento» | Elegir sistema y frontera, hipótesis, ecuación de balance, validez | `modelo`, `procedimiento` |
| **Lazos vectoriales / DSL** | mecanismo dibujado, barras, apoyos, «velocidades y aceleraciones», «fuerzas en los pares» | Plantear el lazo/DSL, proyectar, resolver el sistema, comprobar | `dsl`, `procedimiento` |
| **Lectura de diagramas / catálogos / ábacos** | «a partir del diagrama…», CCT, diagramas de fases, tablas de vapor, catálogos | Entrar y salir del gráfico correctamente, interpolar, unidades | `abaco`, `procedimiento` |
| **Diseño iterativo / dimensionado** | «elige», «dimensiona», «comprueba que cumple», coeficiente de seguridad | Bucle: suponer → calcular → comprobar → corregir | `procedimiento` con paso de iteración |
| **Respuesta breve / conceptual** | preguntas cortas de teoría, test | Definiciones exactas, comparaciones, ejemplos | `defi`, tablas comparativas, test |

## 4. Los procedimientos que se exigen para aprobar
De las soluciones oficiales (o de las tuyas, verificadas) extrae para cada problema-tipo
el **procedimiento paso a paso tal como se puntúa**:
- pasos en orden, con lo que se escribe en cada uno (ecuación, dibujo, hipótesis);
- **comprobaciones que puntúan** (signo con el polo de velocidades, $\eta<1$, unidades,
  orden de magnitud, «verifica las hipótesis») → serán `\comprueba{…}`;
- el **punto de fallo** típico (dónde se pierde la nota) → caja `trampa`;
- el tiempo que se le puede dedicar en el examen.

## 5. La narrativa de la asignatura
Une los bloques en una historia de 3–5 frases: qué problema resuelve cada tema y qué
le pasa al siguiente (p. ej. «la cinemática da $\alpha_i$ y $a_G$ → el análisis de fuerzas
los necesita para D'Alembert → el equilibrado usa esas fuerzas»). Esta cadena ordena los
bloques del dossier y del plan: **lo que alimenta a otro bloque va antes**.

## 5b. Gráficas que se leen en el examen
Anota **qué gráficas** se usan en cada problema del examen y del boletín (tipo de figura, qué
se entra y qué se lee) y **cuántos puntos** dependen de leerlas. Si pasan del ~30 % de algún
examen, el dossier lleva fichas G# integradas en sus temas (`graficas.md`). Contrasta las
lecturas oficiales con la figura: a veces la solución lee mal o el escaneo está deformado.

## 6. Trampas y erratas
- Trampas: dónde fallaron los exámenes resueltos, cambios de convenio entre fuentes,
  datos que sobran o faltan a propósito.
- Erratas: revisa las soluciones oficiales con `verify.py` antes de afirmar nada. Tabla
  «Dónde · Qué pone · Qué es correcto»; di cuándo el resultado final sí es correcto.

## 7. Entregable de la fase: `sintesis.md` + Mapa Mental
1. Escribe `sintesis.md` en la carpeta de construcción con `assets/sintesis_template.md`.
   Es la fuente de verdad del resto del flujo: la estructura del dossier, el plan y las
   hojas salen de aquí. Si el alumno corrige algo en la entrevista, **actualiza este archivo**.
2. Enséñale el **Mapa Mental en el chat**, de tú a tú y como un experto (≤ 25 líneas):
   - de qué va realmente la asignatura (la narrativa, en 2–3 frases);
   - los bloques con su arquetipo y su peso real en nota;
   - los 3–5 procedimientos que deciden el aprobado y dónde se pierde nota;
   - lo que puede reducir o dejar para el test;
   - erratas y límites del material.
   Esto también le demuestra que has leído su material y le sirve por sí solo.
   Todavía **no escribas LaTeX**: el Mapa se valida en la Ronda 1 de la entrevista.
