# Gráficas de examen (obligatorio si el examen se resuelve leyendo gráficas)

En asignaturas de ingeniería (materiales, termo, fluidos, máquinas…) los problemas del examen
**dan una figura en vez del dato**: viscosidad, dureza, velocidad de enfriamiento, $T$ de
recristalización, tensión… y los criterios penalizan fuerte «la lectura incorrecta en una
gráfica». Un dossier sin gráficas en ese caso está incompleto: el alumno lo notará.

**Cómo detectarlo (Fase 1):** cuenta en la radiografía cuántos puntos de cada examen pasan por
leer una figura. Si es más del ~30 %, el dossier enseña a leerlas con lo de abajo, **integrado
en cada tema** (criterio C3): la caja de herramientas una vez (1 página, en el primer tema que la
necesite) y cada ficha G# junto a la teoría y el problema tipo que la usan. **Nada de atlas
aparte al final** ni de decenas de ejemplos generados por script: 1 ficha por tipo de gráfica +
2–3 lecturas para hacer. (El dossier que salió con 44 páginas de atlas fue el peor valorado.)
El arquetipo «lectura de diagramas» de `estructura_dossier.md` §2 usa la `ficha` como módulo
principal; la caja `abaco` sirve para tablas y catálogos sin figura que anotar.

## 1 · Extraer y elegir figuras
1. `python3 scripts/extract_figs.py <scratch>/figs <pdfs de boletines/apuntes>` → hojas de
   contacto etiquetadas. Mira todas.
2. Exámenes escaneados: rasteriza a 150 dpi y **recorta** cada gráfica (PIL `crop`). Comprueba el
   recorte mirando la imagen (los primeros recortes casi siempre cortan ejes o leyendas).
3. Copia a `<build>/figs/` con nombres que digan qué son: `ex_cct.png` (examen real),
   `b_lamont_sae.png` (boletín, limpia), `b_lamont_sae_leida.png` (boletín con la lectura oficial).
   Las versiones «limpia» y «leída» de la misma figura son oro: una para practicar y otra para
   comprobar.

## 2 · Qué lleva (repartido por los temas)
1. **Caja de herramientas** (una vez, ≈ 1 página):
   - las 6 preguntas antes de leer (ejes y unidades, lineal/log, qué distingue las curvas,
     entro con/salgo con, trazar con regla, escribir la lectura con ≈);
   - **cómo leer una escala logarítmica** con un dibujo de una década con sus marcas
     (la mitad de la década es ≈3,16, no 5) y la fórmula $10^{n+x/L}$;
   - tabla de situaciones: entre curvas (interpolar, en log si la familia es de potencias de 10),
     lectura al revés, varios ejes Y, bandas (garantizar = extremo desfavorable), ventana de
     requisitos (intersección de intervalos), curva que termina antes;
   - **tabla de cadenas de gráficas** de cada tipo de problema (salida de una = entrada de otra);
   - trampa con los errores de lectura más caros.
2. **Una «ficha» por tipo de gráfica** (`\begin{ficha}{G#}{título}`), dentro del tema que la usa:
   - ejes, unidades, qué distingue las curvas, entrada y salida;
   - **la gráfica del examen real con la lectura dibujada encima** (`\anotada`, ver abajo);
   - **intuición**: por qué la curva tiene esa forma (física detrás), con un gráfico pgfplots
     propio cuando ayude (p. ej. ley de Newton en escala lineal y log, crecimiento $\sqrt t$,
     regla de mezclas, Hall-Petch). Usa los datos del examen para que conecte;
   - pareja «sin anotar / lectura oficial» del boletín con `\dosfig`;
   - trampas específicas.
3. **Ejercicios de lectura** (`\lect{L# · ...}{G#}{figs/...}{pregunta}`), una tarjeta a ancho
   completo por figura limpia, con líneas «Entro con / Salgo con / Lectura». Soluciones = las
   lecturas de las soluciones oficiales, en la sección de soluciones.
4. En el **plan** cita fichas (G#) y lecturas (L#) en cada día; en las **hojas diarias** añade un
   bloque «B2 · Lectura de gráficas» con `%%L 1 2` (make_hojas.py copia las tarjetas).

## 3 · Dibujar lecturas encima de una figura (`\anotada`)
Macros en los preámbulos: `ficha`, `\anotada{ancho}{archivo}{dibujo}`, estilos tikz `lect`
(flecha roja), `lectl` (línea), `nmk` (número en círculo), `etq` (etiqueta), `zona`, `\nm{n}`,
`\dosfig{a}{pie}{b}{pie}`, `\gr{nombre}` (pastilla de gráfica en las cadenas).
Las coordenadas de `\anotada` van de 0 a 1 con **origen abajo-izquierda**.

**Calibrar antes de dibujar** (si no, las flechas no caen en su sitio):
1. `python3 scripts/calib_grid.py figs/x.png` y mira la rejilla: localiza dos marcas de cada eje.
2. Calcula la posición de cada valor (lineal o log, fórmulas en el script) y conviértela a
   fracción: `(px/W, 1 - py/H)`. Hazlo con un script, no a ojo.
3. **Comprueba la lectura** ampliando la zona a ≥150 dpi y dibujando las líneas: si tu lectura no
   coincide con la oficial, mira primero tu calibración; si persiste, dilo (puede ser errata o
   escaneo deformado) y usa la oficial en la solución.
4. Etiquetas `etq` fuera de las curvas, con el valor leído; numera las partes de los diagramas
   complejos (CCT) con `nmk` y explícalas debajo con `\nm{1}`…

## 4 · Revisión específica
- Mira cada página con fichas a 85 dpi: flechas en su sitio, etiquetas legibles y sin tapar
  curvas, figuras no diminutas (un CCT necesita ≥ 70 % del ancho).
- Las imágenes del boletín pueden traer marcas rojas de la solución: úsalas solo en la versión
  «leída», nunca en un ejercicio de lectura.
- B/N (hojas, y dossier B/N si se pide): las anotaciones rojas se quedan (son pocas y finas);
  comprueba la tinta igualmente.
- Las fichas son cajas `unbreakable` como todas: si una no cabe en una página, divídela en dos
  (figura anotada / intuición y trampas), nunca la partas.
