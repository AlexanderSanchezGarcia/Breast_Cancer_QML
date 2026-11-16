# Ronda 13 · «Defensa TT 2026-B039»: línea del tiempo más ligera, objetivos completos, la 14 y la 15 fusionadas, y cómo se entrenó θ

Cuatro cambios sobre el export de la ronda 12. Todo lo demás se queda igual.
1. **Diapositiva 4:** íconos por etapa y menos texto.
2. **Diapositiva 7:** los seis objetivos específicos, redactados como objetivos.
3. **Diapositivas 14 y 15:** se fusionan en una sola. La parte principal pasa de 31 a **30 diapositivas**, y el video de los mapas de calor se va a un anexo nuevo (135).
4. **Diapositiva 23 (que pasa a ser la 22):** un recuadro con el protocolo de entrenamiento de θ.

Las reglas de las rondas anteriores siguen vigentes. **No inventes ni redondees cifras:** todas salen de este documento.

**Videos.** No cambies el texto alternativo de las imágenes de los videos. Dos imágenes de video cambian de lugar en esta ronda y deben conservar **exactamente** su texto alternativo (ver las secciones 3 y 5).

## Adjunto

| Archivo | Dónde va |
|---|---|
| `mapas_parecido.png` | Diapositiva 14 nueva (derecha) y Anexo 135 |

---

## 1 · Diapositiva 4 · De dónde viene el problema (íconos y menos texto)

- **Composición.** La misma de la ronda 12: cinco etapas unidas por la flecha de tiempo.
- **Íconos.** Encima del nombre de cada etapa, un **ícono de línea nativo**, sencillo y del color de la etapa, de unos 64 px:
  1. un monitor con una mira (CAD);
  2. una placa de rayos X que se convierte en una cuadrícula de píxeles (mamografía digital);
  3. una tabla pequeña de características, con un árbol de decisión (aprendizaje automático);
  4. tres capas de nodos conectados (aprendizaje profundo);
  5. una esfera de Bloch con su flecha (computación cuántica).
- **Hitos más cortos**, sin citas dentro del texto:

| Etapa | Nombre | Años | Hitos (texto exacto) |
|---|---|---|---|
| 1 | Llegan los sistemas CAD | 1967–2012 | «1967: primer análisis de mamografías por computadora» · «1998: la FDA aprueba el primer CAD; en 2012 lo usa el 83% de los centros» |
| 2 | La mamografía se vuelve digital | 1998–2017 | «1998: placas digitalizadas con láser a 6k × 6k píxeles» · «2001: DDSM, 2,620 estudios; 2017: CBIS-DDSM» |
| 3 | Llega el aprendizaje automático | 1998–2012 | «1998: el primer CAD ya usa aprendizaje automático» · «2012: radiómica, más de 200 características por imagen» |
| 4 | Llega el aprendizaje profundo | 2012–2020 | «Desde 2012, las redes convolucionales ganan terreno» · «2020: una IA reduce falsos positivos y negativos» |
| 5 | Llega la computación cuántica | 2019–2026 | «2019: kernels cuánticos» · «2022: primer modelo híbrido cuántico en mamografía (BCDR)» |

- **Recuadro final** de la etapa 5: «**Este trabajo (2026):** codificación cuántica de características radiómicas del CBIS-DDSM, con masas y calcificaciones por separado.»
- **Franja inferior**, igual que en la ronda 12: «El CAD clásico no mejoró la exactitud en la práctica clínica (Fenton et al., 2007; Lehman et al., 2015): de ahí la radiómica y el aprendizaje profundo.»
- **Línea de fuentes** debajo de la franja, en gris y a 13 px: «Fuentes: Winsberg et al., 1967; Retson et al., 2023; Heath et al., 2001; Lee et al., 2017; Lambin et al., 2012; Mashekova et al., 2025; Abdelhafiz et al., 2019; McKinney et al., 2020; Havlíček et al., 2019; Azevedo et al., 2022.»
- **Pasos:** cinco, uno por etapa. Las notas no cambian.

## 2 · Diapositiva 7 · Objetivos

- **El objetivo general** se queda como está.
- **Los seis específicos**, en dos columnas de tres. Cada uno lleva su número (OE-1 … OE-6) y la frase completa de abajo, en tamaño legible (al menos 20 px). Deben verse completos: si no caben, reduce el objetivo general a 22 px, pero no quites texto.
  - **OE-1** · **Construir** un *pipeline* que obtenga, de cada mamografía y su máscara, 12 características radiómicas escaladas a ángulos, con masas y calcificaciones por separado.
  - **OE-2** · **Implementar** cinco representaciones del mismo vector: tres clásicas y dos cuánticas con capa de parámetros fijos.
  - **OE-3** · ❶ **Comparar** la separabilidad de las cinco representaciones con métricas de kernel y métricas geométricas.
  - **OE-4** · ❷ **Entrenar** un mismo clasificador MLP sobre las cinco representaciones, con idéntico protocolo.
  - **OE-5** · ❷ **Evaluar** si las diferencias de separabilidad se reflejan en la clasificación binaria.
  - **OE-6** · **Analizar** las restricciones del simulador y de un procesador real para valorar la viabilidad en salud.
- **Verbos en negritas**, como arriba. Los marcadores ❶ y ❷ con el mismo estilo de las demás diapositivas.
- **Pie, en gris:** «Versión resumida de los objetivos específicos; texto completo en el reporte y en el Anexo 132.»
- **Pasos:** dos, el objetivo general y luego los seis específicos.
- **Diapositiva 29 (que pasa a ser la 28), «Los seis objetivos se cumplieron»:** usa estas mismas frases, con el verbo en negritas, en lugar de las versiones cortas de una palabra.

## 3 · Diapositivas 14 y 15 → una sola: la nueva 14

Se eliminan la diapositiva 14 («El kernel cuántico ve casi todos los pares de lesiones como ortogonales») y la 15 («Por qué: el entrelazamiento…»). En su lugar va **una sola diapositiva 14**:
- **Etiqueta:** «03 · Resultados», con el marcador ❶ Separabilidad.
- **Título:** «❶ El kernel cuántico se concentra porque el circuito entrelaza casi al máximo».
- **Izquierda (unos 60% del ancho):** la imagen de las dos esferas de Bloch que hoy está en la diapositiva 15, la misma imagen, con su texto alternativo **exactamente igual**: «Video: el entrelazamiento lleva el qubit de cada lesión al centro de la esfera en C4 y lo deja lejos del centro en C5».
- **Derecha, arriba:** `mapas_parecido.png`, más pequeño, con este pie: «Parecido entre 40 lesiones de masas: con el RBF hay toda una gama (mediana 0.60); con C4 solo queda la diagonal (mediana 0.0022)». Su texto alternativo es «Mapas de parecido entre 40 lesiones: RBF clásico y kernel cuántico C4». **No debe empezar con «Video».**
- **Derecha, abajo:** tres cifras del circuito, una por renglón, con la cifra grande y el rótulo pequeño:
  - «0.96 · 0.43» · entrelazamiento de Meyer-Wallach de C4 y C5 (0 = qubits independientes, 1 = máximo);
  - «0.05 · 0.69» · longitud media de la flecha de un qubit en C4 y C5 (1 = sobre la superficie);
  - «÷2 por qubit» · en C4, la varianza del parecido entre lesiones se reduce a la mitad con cada qubit añadido.
- **Franja inferior**, una línea: «Qubits casi en el centro → estados casi ortogonales entre sí → el parecido no distingue benignas de malignas, y los 12 valores medidos casi no varían entre lesiones.»
- **Pasos:** ninguno. El primer clic reproduce la animación.
- **Notas:** *Tiempo objetivo: 1:20.* «Este es el hallazgo central de separabilidad y su causa. A la derecha, el parecido entre 40 lesiones: con el kernel clásico hay toda una gama de parecidos; con el cuántico solo queda la diagonal, cada lesión se parece a sí misma y a casi nadie más. Eso se llama concentración del kernel. ¿Por qué ocurre? [Clic: animación.] Cada punto es el qubit de una lesión. Al sumar los acoplamientos ZZ, el qubit se entrelaza con los otros once y su flecha se encoge hacia el centro: por sí solo deja de tener una dirección definida. Con C4 el entrelazamiento es casi máximo, 0.96 de 1; con C5 es intermedio. Si cada qubit queda en el centro, dos lesiones distintas se ven casi ortogonales y los valores que medimos casi no cambian de una lesión a otra. Además, en C4 cada qubit añadido reduce a la mitad la variación del parecido: con más qubits sería peor. [Si preguntan por las métricas de los circuitos: Anexo 125. Por la capa fija sobre la esfera: Anexo 133. Por el kernel proyectado: Anexo 134. Por la escala de los ángulos: Anexo 135.]»

## 4 · Diapositiva 23 (pasa a ser la 22) · ¿Y si se entrenan los parámetros θ?

- **Igual que hoy**, más un recuadro a la derecha o debajo con el título **«Cómo se entrenó θ»** y estas cuatro líneas:
  1. «Mismo protocolo del M7: 5 *folds* agrupados por paciente sobre el entrenamiento y parada temprana con el 15% de los pacientes; el modelo final se entrena con todo el entrenamiento y se evalúa una sola vez en prueba.»
  2. «Los 24 ángulos de la capa se entrenan junto con la red, partiendo del sorteo del diseño (semilla 42), con tasa de aprendizaje 10⁻² para θ.»
  3. «El gradiente es exacto: se retropropaga a través del vector de estado del simulador; la mejor época quedó entre la 4 y la 27.»
  4. «En un procesador real haría falta *parameter-shift*: unas 205 h por mapa para 50 épocas sobre todo el entrenamiento, contra 3.4 min en simulación.»
- **Notas:** después de la primera frase, añade: «Lo variacional es esto: un optimizador clásico ajusta los ángulos del circuito para reducir el error del clasificador, igual que ajusta los pesos de la red.»

## 5 · Anexo nuevo 135 · La concentración al subir la escala de los ángulos

- **Formato:** el de los anexos de figura, con el pie «Anexo 135 / 135».
- **Contenido:** la imagen `mapas_parecido.png` a todo lo disponible, con texto alternativo **exactamente** igual al del video de la antigua diapositiva 14: «Video con datos reales: mapas de calor 40 por 40 del kernel RBF clásico y del kernel cuántico C4; al subir la escala de ángulos de c = 0.02 a c = 1, el mapa de C4 se vacía hasta quedar solo la diagonal». Un script le superpone el video.
- **Una línea debajo:** «Con ángulos pequeños el kernel cuántico se parece al clásico; al subir la escala a c = 1, la del diseño, solo queda la diagonal.»
- **Notas:** las de la antigua diapositiva 14, sin «Tiempo objetivo», empezando con «[Anexo: usar si preguntan qué pasa al cambiar la escala de los ángulos.]».
- **Índice de anexos:** en «Resultados», añade «135 · Concentración y escala de los ángulos». Todos los anexos pasan a «Anexo N / 135».

## 6 · Numeración y referencias

- **Parte principal: 30 diapositivas.** Contadores «n / 30». Las antiguas 16–31 bajan un número (16 → 15, …, 31 → 30).
- **Referencias cruzadas en notas y textos.** Toda mención de una diapositiva 16 o mayor baja uno, y las menciones de la 14 o la 15 pasan a la 14. Hoy hay estas:
  - notas de la 6 y de la 12: «diapositiva 23» → «diapositiva 22»;
  - en anexos: «diapositiva 24» → 23, «diapositiva 17» → 16, «diapositiva 26» → 25 y «diapositiva 25» → 24;
  - la mención de la «diapositiva 7» no cambia.
- **Tiempos.** La diapositiva fusionada dura 1:20; actualiza los acumulados desde ahí. El total planeado baja de 23:50 a 23:10.

## 7 · Comprobación final

- [ ] 30 diapositivas principales con «n / 30»; anexos 1–135 con «Anexo N / 135».
- [ ] La diapositiva 4 tiene un ícono por etapa, los hitos cortos y la línea de fuentes.
- [ ] La diapositiva 7 muestra los seis objetivos específicos completos, con el verbo en negritas; la 28 usa las mismas frases.
- [ ] La nueva 14 tiene la imagen de las esferas con el texto alternativo «Video: el entrelazamiento…» sin cambios, los mapas de parecido, las tres cifras del circuito y la franja inferior.
- [ ] La nueva 22 tiene el recuadro «Cómo se entrenó θ» con sus cuatro líneas.
- [ ] El Anexo 135 tiene la imagen con el texto alternativo «Video con datos reales: mapas de calor 40 por 40…» exacto y su entrada en el índice.
