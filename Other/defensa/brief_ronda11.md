# Ronda 11 · «Defensa TT 2026-B039»: observaciones de la primera presentación

Esta ronda incorpora las observaciones de los directores y del público en la primera presentación, y los cambios del reporte técnico corregido. Son muchos cambios, así que van en este orden:
1. **Archivos adjuntos.**
2. **Nuevo orden de la parte principal**: 31 diapositivas, con tabla de correspondencias.
3. **Cambios generales**, que aplican a todo el deck.
4. **Diapositiva por diapositiva**: solo las nuevas o las que cambian.
5. **Anexos**: renumeración de las tablas, anexos nuevos e índices.
6. **Comprobación final.**

Las reglas de las rondas anteriores siguen vigentes:
- **No inventes ni redondees cifras.** Todas salen de este documento o de la diapositiva actual.
- Dibujos nativos con una línea de texto de apoyo; las analogías van solo en las notas.
- Colores de clase: benigna `#008300`, maligna `#4a3aa7`.

**Videos.** No cambies el texto alternativo de las imágenes de los siete videos. El del video de los disparos debe seguir empezando con «Video: 10 rondas reales de 1,024 disparos…», también ahora que va en un anexo. Ninguna imagen nueva puede empezar con «Video».

**Imágenes adjuntas.** Si no puedes incrustar un PNG adjunto, deja en su lugar un marco vacío `<div data-img-path="NOMBRE.png"></div>` del tamaño indicado, con el nombre exacto del archivo. Un script los llena después de exportar.

---

## 1. Archivos adjuntos

| Archivo | Dónde va |
|---|---|
| `mamografia_completa.png` | Diapositiva 8, izquierda (mamografía completa con la lesión marcada en rojo) |
| `roi_masa_benigna.png`, `roi_masa_maligna.png`, `roi_calc_benigna.png`, `roi_calc_maligna.png` | Diapositiva 8, derecha (recortes de la región de interés con el contorno de la máscara en rojo) |
| `bloch_c4_c5.png` | Diapositiva 15 (dos esferas de Bloch) |

Las cinco imágenes de la diapositiva 8 no llevan títulos: ponlos tú, en español, como se indica abajo.

## 2. Nuevo orden de la parte principal (31 diapositivas)

| # nuevo | Diapositiva | Antes | Cambio | Tiempo |
|---|---|---|---|---|
| 1 | Portada | 1 | orden de los directores | 0:20 |
| 2 | **Agenda** | — | **nueva** | 0:20 |
| 3 | Detectar a tiempo cambia la supervivencia | 2 | — | 0:55 |
| 4 | **De dónde viene el problema: 60 años de CAD en mamografía** | — | **nueva** | 0:45 |
| 5 | Estado del arte | 3 | — | 1:00 |
| 6 | La pregunta de investigación | 4 | **texto nuevo de la pregunta** | 0:45 |
| 7 | **Objetivos** | — | **nueva** | 0:40 |
| 8 | **Con qué se trabajó: de la mamografía a 12 números** | — | **nueva** | 0:35 |
| 9 | Del mamograma a la comparación: el proceso del trabajo | 5 | — | 0:50 |
| 10 | Cinco representaciones del mismo vector | 6 | «variacional» → «capa de parámetros fijos» | 0:50 |
| 11 | Un qubit es una flecha en una esfera | 7 | — | 1:10 |
| 12 | **El circuito: mapa de características y capa de parámetros fijos** | — | **nueva** | 0:50 |
| 13 | Dos formas de leer el estado | 8 | — | 0:50 |
| 14 | ① El kernel cuántico ve casi todos los pares como ortogonales | 9 | — | 1:20 |
| 15 | **① Por qué: el entrelazamiento deja cada qubit casi en el centro de la esfera** | — | **nueva** | 0:40 |
| 16 | ① Los kernels cuánticos no separan mejor | 10 | — | 1:00 |
| 17 | ① Las representaciones tampoco separan mejor | 11 | una línea nueva | 0:45 |
| 18 | ① t-SNE | 12 | — | 0:25 |
| 19 | ② Cómo se lee una curva ROC | 13 | — | 0:50 |
| 20 | ② El mismo MLP clasifica peor | 14 | — | 0:40 |
| 21 | ② Con árboles, bosques y boosting, tampoco | 15 | — | 0:45 |
| 22 | ② La pérdida está en la lectura | 16 | — | 1:00 |
| 23 | **② ¿Y si se entrenan los parámetros θ?** | — | **nueva** (antes solo en el Anexo 12) | 0:35 |
| 24 | ① ② Resumen | 17 | — | 0:40 |
| 25 | La ventaja cuántica sí existe | 18 | — | 1:15 |
| 26 | La ventaja aparece cuando la tarea sigue la geometría del circuito | 19 | — | 1:00 |
| 27 | Simular 12 qubits fue barato; entrenar θ, no | 20 | nota con Anexo 123 | 0:55 |
| — | ~~Medir en hardware sería el problema~~ | 21 | **pasa a Anexo 123** | — |
| 28 | **Tres cosas que se llevan** | — | **nueva** | 0:40 |
| 29 | Los seis objetivos se cumplieron | 22 | textos de los objetivos nuevos | 0:50 |
| 30 | Lo que sigue | 23 | etiqueta y dos líneas | 0:35 |
| 31 | Gracias | 24 | orden de los directores | 0:05 |
| 32–34 | Índices de anexos, figuras y tablas | 25–27 | entradas nuevas y «Tabla» | — |

- **Contadores.** Pasan a «n / 31». Actualiza el «Tiempo objetivo» y el acumulado de las notas con la columna de tiempos. El total planeado es de **23:50** a 130 palabras por minuto. El autor ajusta el discurso para quedar en 20 minutos (su ritmo real es más rápido).
- **Referencias cruzadas.** Las menciones de una diapositiva por número en notas y textos se actualizan con la columna «Antes» → «# nuevo». La antigua 21 pasa a «Anexo 123».

### Etiquetas de sección

| Sección | Diapositivas |
|---|---|
| 01 · Contexto | 3, 4 y 5 |
| 01 · Pregunta | 6 y 7 |
| 02 · Datos | 8 |
| 02 · Método | 9 |
| 02 · Diseño | 10 |
| 02 · Idea | 11, 12 y 13 |
| 03 · Resultados | 14 a 26 |
| 04 · Viabilidad | 27 |
| 05 · Conclusiones | 28 y 29 |
| **06 · Trabajo futuro** (antes «06 · Cierre») | 30 |

## 3. Cambios generales

1. **Directores.** En la portada y en «Gracias», y también en las notas de la portada: primero «Dra. Ana María Winfield Reyes», luego «Dr. Jesús Yaljá Montiel Pérez».
2. **«Capa de parámetros fijos».** En todo el deck, donde se describan C4 o C5 de este trabajo, «circuito variacional», «capa variacional» o «transformación cuántica variacional» pasan a **«capa de parámetros fijos»** o **«transformación cuántica con capa de parámetros fijos»**. Excepción: el título del trabajo en la portada no cambia, porque es el título registrado.
3. **«Cuadro» → «Tabla».** El reporte ahora dice «Tabla», y su numeración cambió porque se añadieron tablas. Ver la sección 5.1.
4. **Esquina superior izquierda libre.** En todas las diapositivas salvo la portada, deja libre un área de unos 260 × 44 px en la esquina superior izquierda: ni texto ni dibujos. Un script pondrá ahí, después de exportar, un botón discreto con la sección actual que regresa a la agenda. **No crees tú ese botón.**
5. **Signos y formato.** Miles con coma (3,568), punto decimal y porcentaje pegado al número (74%), como en el reporte.

## 4. Diapositiva por diapositiva

### 1 · Portada
- «Directores», en dos renglones: «Dra. Ana María Winfield Reyes» / «Dr. Jesús Yaljá Montiel Pérez». Lo demás, igual.
- **Notas:** «…dirigido por la doctora Ana María Winfield Reyes y el doctor Jesús Yaljá Montiel Pérez.»

### 2 · NUEVA · Agenda
- Sin etiqueta de sección. Título: **«Agenda»**. Estilo del resto del deck (no el de la portada). Pie con «2 / 31».
- Cuadrícula de 2 × 3. Cada bloque lleva su número grande en el color de acento y una línea gris debajo:
  1. **01 · Contexto y pregunta**: de dónde viene el problema, qué se había hecho, la pregunta y los objetivos.
  2. **02 · Método**: los datos, las cinco representaciones y el circuito.
  3. **03 · Resultados**: ① separabilidad, ② clasificación y cuándo aparece la ventaja cuántica.
  4. **04 · Viabilidad**: qué costó simular el circuito.
  5. **05 · Conclusiones**: tres resultados y los seis objetivos.
  6. **06 · Trabajo futuro**: de cada limitación, una línea de trabajo.
- Los marcadores ① y ② con el mismo estilo de las diapositivas de resultados.
- **Cada bloque es un enlace a la primera diapositiva de su sección**: 3, 8, 14, 27, 28 y 30. Usa la misma navegación por `#N` que ya tienen los índices de anexos.
- Sin pasos.
- **Notas:** *Tiempo objetivo: 0:20.* «La presentación tiene seis partes: el contexto y la pregunta, el método, los resultados en dos ejes (separabilidad y clasificación), la viabilidad, las conclusiones y el trabajo futuro. [Durante las preguntas: desde cualquier diapositiva, el botón de arriba a la izquierda regresa aquí, y cada bloque lleva a su sección.]»

### 4 · NUEVA · De dónde viene el problema: 60 años de CAD en mamografía
- Etiqueta «01 · Contexto». Título: **«De dónde viene el problema: seis décadas de diagnóstico asistido en mamografía»**.
- Línea del tiempo horizontal con estos hitos, en este orden y con estas palabras. Año arriba, hito abajo, una línea cada uno:
  - **1967**: Primer análisis de mamografías por computadora, con escaneo óptico (Winsberg et al.).
  - **1998**: La FDA aprueba el primer sistema CAD comercial para tamizaje mamográfico (ImageChecker M1000).
  - **2001**: DDSM: 2,620 estudios de tamizaje digitalizados para investigación (Heath et al.).
  - **2007 y 2015**: En la práctica clínica, el CAD clásico no mejora la exactitud: baja la especificidad (de 90.2% a 87.2%) y aumentan las biopsias (+19.7%) (Fenton et al.; Lehman et al.).
  - **2012**: Radiómica: extraer muchas características cuantitativas de las imágenes médicas (Lambin et al.).
  - **2017**: CBIS-DDSM: versión curada del DDSM, con segmentaciones y diagnóstico patológico (Lee et al.).
  - **2019**: Kernels cuánticos: codificar los datos en el espacio de Hilbert (Havlíček et al.).
  - **2020**: Un sistema de IA reduce falsos positivos y falsos negativos en el tamizaje (McKinney et al.).
  - **2022**: Primer modelo híbrido cuántico en mamografía, con el conjunto BCDR; propone separar masas y calcificaciones (Azevedo et al.).
  - **2026 · Este trabajo**: codificación cuántica de características radiómicas del CBIS-DDSM, con masas y calcificaciones por separado y medición de la separabilidad. Resáltalo en el color de acento.
- Debajo, en gris y en una línea: «Del CAD con reglas fijas a la radiómica y al aprendizaje profundo; la computación cuántica es la línea más reciente.»
- Pasos: 1) 1967–2001, el CAD clásico; 2) 2007–2017, sus límites, la radiómica y los datos curados; 3) 2019–2022, el aprendizaje profundo y lo cuántico; 4) este trabajo.
- **Notas:** *Tiempo objetivo: 0:45.* «El diagnóstico asistido por computadora en mamografía tiene casi sesenta años. Los primeros sistemas comerciales llegaron en 1998, pero estudios grandes de 2007 y 2015 mostraron que el CAD clásico no mejoraba la exactitud en la práctica. De ahí vinieron dos respuestas: la radiómica, que mide la imagen de forma explícita, y el aprendizaje profundo. La computación cuántica es la línea más reciente, y en mamografía el antecedente directo es Azevedo et al. Este trabajo retoma dos de sus propuestas de trabajo futuro: separar masas y calcificaciones y mirar cómo se distribuyen los datos en el espacio cuántico.»

### 6 · La pregunta de investigación (antes 4)
- Sustituye la pregunta por este texto exacto, el del reporte corregido:
  «¿En qué medida las transformaciones cuánticas **con capa de parámetros fijos** implementadas mediante *ZZFeatureMap* y *PauliFeatureMap* en Qiskit modifican la separabilidad de clases benigno/maligno de características radiómicas extraídas de mamografías del CBIS-DDSM, y hasta qué punto esa diferencia se refleja en la capacidad de clasificación de una misma red neuronal clásica, en comparación con representaciones clásicas construidas a partir del mismo vector de características?»
- Conserva los marcadores ① (separabilidad) y ② (clasificación) donde están.
- **Notas:** añade al final: «Digo "con capa de parámetros fijos" y no "variacional" porque los parámetros de esa capa no se entrenan: se sortean una vez. La versión entrenada está en la diapositiva 23.»
- El Anexo 10 («Pregunta de investigación completa») usa el mismo texto nuevo.

### 7 · NUEVA · Objetivos
- Etiqueta «01 · Pregunta». Título: **«Objetivos»**.
- Arriba, en un recuadro de acento, el **objetivo general**:
  «Analizar el efecto de dos transformaciones cuánticas con capa de parámetros fijos, basadas en *ZZFeatureMap* y *PauliFeatureMap*, sobre la separabilidad benigno/maligno de características radiómicas de mamografías del CBIS-DDSM, en comparación con representaciones clásicas construidas a partir del mismo vector de características, para determinar si las diferencias de separabilidad se reflejan en la clasificación de un mismo clasificador neuronal.»
- Debajo, los seis específicos en dos columnas de tres, cada uno con su número (OE-1…OE-6) y una versión corta en negritas, seguida del texto completo en tamaño menor:
  1. **Datos:** Construir un *pipeline* que obtenga, a partir de cada mamografía DICOM del CBIS-DDSM y de su máscara, un vector de *k* características radiómicas seleccionadas y escaladas a ángulos, procesando masas y calcificaciones como subproblemas independientes.
  2. **Representaciones:** Implementar cinco representaciones del mismo vector de entrada, todas de dimensión *k*: tres clásicas (sin transformación, PCA lineal y Kernel PCA con kernel RBF) y dos cuánticas simuladas en Qiskit (*ZZFeatureMap* y *PauliFeatureMap* con términos Y y ZZ, seguidas de una misma capa RealAmplitudes de parámetros fijos).
  3. **① Separabilidad:** Comparar la separabilidad benigno/maligno de las cinco representaciones mediante métricas de kernel (*kernel-target alignment* y *geometric difference* frente a kernels clásicos de referencia) y métricas geométricas (índice de Davies-Bouldin y razón de Fisher), por separado para masas y calcificaciones.
  4. **② Clasificador:** Entrenar un mismo clasificador MLP sobre cada una de las cinco representaciones, con idéntica arquitectura, hiperparámetros y protocolo de entrenamiento.
  5. **② Relación:** Evaluar si las diferencias de separabilidad observadas en el objetivo específico 3 se reflejan en la capacidad de clasificación binaria, comparando las métricas AUC-ROC, F1-Score, Accuracy, Precision y Recall obtenidas por el MLP en las cinco condiciones y analizando la correlación entre el ordenamiento de separabilidad y el de clasificación, con todos los resultados reportados por separado para masas y calcificaciones del CBIS-DDSM.
  6. **Viabilidad:** Analizar los beneficios y las limitaciones prácticas, incluidas las restricciones computacionales del simulador cuántico y el número de mediciones que requeriría un procesador real, para valorar la viabilidad de aplicar estas técnicas en un contexto de salud.
- Si no cabe, deja en la diapositiva solo las versiones cortas y el objetivo general, y pon el texto completo de los seis en un anexo nuevo, «Objetivos específicos completos» (Anexo 132; ver la sección 5.2).
- Pasos: 1) objetivo general; 2) los seis específicos.
- **Notas:** *Tiempo objetivo: 0:40.* «El objetivo general es analizar si estas dos transformaciones cambian la separabilidad y si ese cambio llega a la clasificación. Los específicos siguen el orden del trabajo: datos, representaciones, separabilidad, clasificador, relación entre ambas y viabilidad. Al final regreso a ellos para mostrar que se cumplieron.»

### 8 · NUEVA · Con qué se trabajó: de la mamografía a 12 números
- Etiqueta «02 · Datos». Título: **«Con qué se trabajó: de la mamografía a 12 números»**.
- **Izquierda:** `mamografia_completa.png`, con el pie «Mamografía completa del CBIS-DDSM (mediana: 5,037 × 2,960 píxeles); en rojo, la lesión marcada por un radiólogo».
- **Derecha:** cuadrícula de 2 × 2 con los cuatro recortes, cada uno con su rótulo arriba: «Masa benigna» (`roi_masa_benigna.png`), «Masa maligna» (`roi_masa_maligna.png`), «Calcificación benigna» (`roi_calc_benigna.png`) y «Calcificación maligna» (`roi_calc_maligna.png`). Pie del grupo: «Región de interés recortada a resolución original; en rojo, el contorno de la máscara».
- **Abajo**, una franja con tres cifras grandes y su rótulo:
  - «3,568 lesiones · 1,566 pacientes» (debajo, en pequeño: 1,696 masas y 1,872 calcificaciones);
  - «67 características radiómicas» (forma, intensidad y textura, con PyRadiomics);
  - «12 seleccionadas → 12 qubits».
- Pasos: 1) mamografía; 2) recortes; 3) cifras.
- **Notas:** *Tiempo objetivo: 0:35.* «Así se ven los datos. Una mamografía completa tiene unos cinco mil por tres mil píxeles, demasiados para un circuito. Por eso se recorta la región de la lesión con la máscara del radiólogo, a resolución original, y de ella se miden 67 características de forma, intensidad y textura. De las 67 se eligen 12, una por qubit. Masas y calcificaciones se procesan por separado en todo el trabajo.»

### 10 · Cinco representaciones (antes 6)
- Solo el cambio general: en C4 y C5, «… seguidos de una capa de parámetros fijos».

### 12 · NUEVA · El circuito: mapa de características y capa de parámetros fijos
- Etiqueta «02 · Idea». Título: **«El circuito: un mapa que codifica y una capa fija que permite leer»**.
- Diagrama nativo de circuito con **4 qubits ilustrativos** (en el trabajo son 12), de izquierda a derecha, en tres bloques rotulados arriba:
  1. **«Mapa de características»**: en cada qubit, H y luego P(2xᵢ) (en C4) o R_Y(2xᵢ) (en C5); después, un bloque «ZZ» entre cada par de qubits, con fase 2(π − xᵢ)(π − xⱼ). Rótulo debajo: «codifica cada característica y el producto de cada par (66 pares con 12 qubits)».
  2. **«Capa de parámetros fijos»**: R_Y(θ) en cada qubit, una cadena de CNOT entre vecinos y otra fila de R_Y(θ). Rótulo debajo: «24 ángulos θ sorteados una sola vez (semilla 42); no se entrenan».
  3. **«Medición»**: un medidor en cada qubit, con el rótulo «12 valores ⟨Zᵢ⟩ → al clasificador».
- Debajo, dos recuadros pequeños lado a lado:
  - **«¿Por qué ZZ y Pauli Y?»** ZZ codifica productos entre pares de características. C5 comparte exactamente el mismo ZZ y solo cambia el eje del giro de un qubit (Y en lugar de Z), así que la comparación aísla una sola variable. Con Z, el circuito sería idéntico a C4; con X, no codificaría nada.
  - **«¿Para qué la capa fija?»** El mapa solo cambia fases, y medir en Z no ve fases: sin la capa, C4 daría ⟨Zᵢ⟩ = 0 con cualquier lesión. Con θ fijo, la capa equivale a elegir la base en la que se mide.
- Pasos: 1) mapa; 2) capa fija; 3) medición; 4) los dos recuadros.
- **Notas:** *Tiempo objetivo: 0:50.* «El circuito tiene tres partes. El mapa de características pone cada número en un qubit y acopla cada par con una compuerta ZZ, que codifica su producto. La capa de parámetros fijos es la función real_amplitudes de Qiskit: giros en Y, una cadena de CNOT y otra fila de giros, con 24 ángulos sorteados una sola vez. Sin ella no veríamos nada: el mapa ZZ solo cambia fases y medir en Z no ve fases. Con los ángulos fijos, la capa no aprende: equivale a elegir en qué base medimos. [Si preguntan por qué no se entrena: diapositiva 23 y Anexo 11. Si preguntan los detalles de la capa: Anexo 124. Si preguntan por qué 12 qubits: Anexo 15. Si preguntan por qué Pauli Y: Anexo 18.]»

### 15 · NUEVA · Por qué: el entrelazamiento deja cada qubit casi en el centro de la esfera
- Etiqueta «03 · Resultados» con el marcador ①. Título: **«① Por qué: el entrelazamiento deja cada qubit casi en el centro de la esfera»**.
- Imagen `bloch_c4_c5.png` al centro, a todo lo ancho disponible (marco de unos 1100 × 580 px si no puedes incrustarla).
- A la derecha o debajo, tres líneas:
  - «Cada punto es una lesión: el estado del qubit de la primera característica.»
  - «C4: entrelazamiento casi máximo (0.96 de 1) → cada qubit queda casi en el centro (longitud media 0.05).»
  - «C5: entrelazamiento intermedio (0.43) → los puntos se reparten por el eje z (0.69).»
- Pie, en gris: «Un qubit sin entrelazar estaría sobre la superficie (longitud 1). Datos: 200 lesiones de masas, sin la capa fija (X13).»
- Sin pasos.
- **Notas:** *Tiempo objetivo: 0:40.* «Esta imagen explica la diapositiva anterior. Cuando los qubits están muy entrelazados, cada uno por separado deja de tener un estado definido y su flecha se encoge hacia el centro de la esfera. Con C4 el entrelazamiento es casi máximo, y todos los puntos quedan apiñados en el centro: por eso dos lesiones distintas se ven casi ortogonales y sus valores medidos se parecen tanto. Con C5 el giro en Y reparte los puntos por el eje vertical. [Si preguntan por métricas de los circuitos: Anexo 125.]»

### 17 · Las representaciones tampoco separan mejor (antes 11)
- Añade una línea al pie, en gris: «Con intervalos *bootstrap*: en calcificaciones, C4 y C5 quedan significativamente por debajo de C1 en Davies-Bouldin y alineamiento; en masas, solo C5 en Davies-Bouldin. Ninguna métrica mejora con lo cuántico.»
- **Notas:** añade al final: «[Si preguntan por la significancia o por los vectores estandarizados: Anexos 129 y 130.]»

### 23 · NUEVA · ¿Y si se entrenan los parámetros θ?
- Etiqueta «03 · Resultados» con el marcador ②. Título: **«② ¿Y si se entrenan los parámetros θ? Mejora poco y no alcanza a C1»**.
- Gráfica nativa de puntos conectados: AUC en el conjunto de prueba, de «θ fijo» a «θ entrenado», con una línea punteada para C1 en cada panel. Dos paneles:
  - **Masas** (C1 = 0.651): C4 0.530 → 0.533; C5 0.581 → 0.585.
  - **Calcificaciones** (C1 = 0.769): C4 0.633 → 0.674; C5 0.652 → 0.671.
- Una línea debajo: «Entrenar θ junto con la red gana de 0.00 a 0.05 de AUC en validación cruzada, sin significancia, y en los cuatro casos sigue por debajo de C1 con diferencias significativas.»
- Sin pasos.
- **Notas:** *Tiempo objetivo: 0:35.* «Esta es la versión variacional en sentido estricto: entrenar los 24 ángulos de la capa junto con la red, con gradientes exactos del simulador. Mejora poco y nunca alcanza a C1. Entrenar no rescata la lectura de 12 valores. En simulación cuesta minutos; en un procesador real, con la regla de parameter-shift, cientos de horas. [Detalle: Anexo 12.]»

### 27 · Simular 12 qubits fue barato (antes 20)
- **Notas:** al final del corchete «[Si preguntan hasta cuántos qubits caben: …]», añade «Si preguntan si funcionaría en un procesador real: Anexo 123.»

### 28 · NUEVA · Tres cosas que se llevan
- Etiqueta «05 · Conclusiones». Título: **«Tres cosas que se llevan»**.
- Tres tarjetas grandes numeradas, en este orden. Cada una tiene una frase en negritas y una línea de evidencia:
  1. **Con las etiquetas reales, codificar en un circuito no separó mejor las lesiones.** El kernel se concentra (similitud mediana de 0.003 contra 0.61 del RBF) y la diferencia geométrica, de 1.40 a 1.70, queda lejos de √N ≈ 14. No depende de la muestra ni de la escala de los ángulos.
  2. **La información no se pierde al codificar, sino al leer 12 números.** Con el kernel completo, el QSVM empata con el SVM clásico; con los 12 valores esperados, el MLP pierde de 0.07 a 0.14 de AUC.
  3. **La ventaja cuántica aparece cuando las etiquetas siguen la geometría del circuito.** Con el etiquetado de Huang et al., el kernel cuántico llega a 0.998 y 0.994 frente a 0.800 y 0.824 del mejor clásico; el diagnóstico benigno/maligno no sigue esa geometría.
- Pasos: una tarjeta por clic.
- **Notas:** *Tiempo objetivo: 0:40.* «Si se llevan tres cosas, que sean estas. Primera: con las etiquetas reales no hubo mejor separabilidad, y la razón es medible, el kernel se concentra. Segunda: el estado cuántico sí guarda la información; lo que la pierde es leer solo doce números. Tercera: la ventaja existe, y el método la detecta cuando la tarea sigue la geometría del circuito; esta tarea no la sigue.»

### 29 · Los seis objetivos se cumplieron (antes 22)
- Actualiza el texto de cada objetivo con las versiones cortas de la diapositiva 7 (Datos, Representaciones, ① Separabilidad, ② Clasificador, ② Relación, Viabilidad). La evidencia de cada fila no cambia.

### 30 · Lo que sigue (antes 23)
- Etiqueta: **«06 · Trabajo futuro»**.
- El carril «En la codificación» pasa a: «Mapas que no se concentren sin perder la interacción: calibrar la escala de los ángulos la elimina (Anexo 126).»
- El carril «En la lectura» pasa a: «Leer del estado más que 12 valores: el kernel completo conserva la información (QSVM).»
- El carril «En hardware» pasa a: «Simular con el ruido de un dispositivo real y medir una muestra pequeña en un procesador cuántico; con 200 lesiones, una matriz de kernel exige 19,900 circuitos.»
- «En datos», igual. Ajusta las notas a estos textos.

### 31 · Gracias (antes 24)
- «Directores», en dos renglones: «Dra. Ana María Winfield Reyes» / «Dr. Jesús Yaljá Montiel Pérez». Lo demás, igual.

## 5. Anexos

### 5.1 «Cuadro» → «Tabla», con la numeración nueva (anexos 87–122)
El reporte corregido usa «Tabla» y tiene cuatro tablas nuevas (11, 15, 16 y 17). Las tablas de los anexos 87–122 conservan su **número de anexo**; cambia el rótulo.
- **Rótulo.** En el título y en el `data-label`, «Cuadro N · título (parte k de n)» pasa a «Tabla M · título (parte k de n)», con esta correspondencia:
  - Cuadros 1–10 → Tablas 1–10 (mismo número);
  - Cuadro 11 → Tabla 12; Cuadro 12 → Tabla 13; Cuadro 13 → Tabla 14;
  - Cuadro 14 → Tabla 18; Cuadro 15 → 19; 16 → 20; 17 → 21; 18 → 22; 19 → 23; 20 → 24; 21 → 25; 22 → 26; 23 → 27; 24 → 28; 25 → 29; 26 → 30; 27 → 31; 28 → 32; 29 → 33; 30 → 34; 31 → 35; 32 → 36; 33 → 37; 34 → 38; 35 → 39; 36 → 40.
- **Texto alternativo** de la imagen: «Tabla del reporte M» (o «Tabla del reporte M, parte k»).
- **Notas y textos.** Aplica la misma correspondencia a toda mención de un cuadro en cualquier diapositiva, nota o índice. Por ejemplo, «Resumen completo (Cuadro 23)» del Anexo 27 pasa a «(Tabla 27)».
- **Imágenes.** El script las reemplaza después de exportar con las tablas del reporte nuevo. No las cambies tú.

### 5.2 Anexos nuevos (al final, después del 122)

| N | Título | Contenido |
|---|---|---|
| **123** | Medir el kernel en hardware | **Exactamente la antigua diapositiva 21**: el video de los disparos con su mismo texto alternativo; arriba, «Una matriz de 200 lesiones = **19,900 circuitos × 1,024 disparos ≈ 20 millones de ejecuciones**»; y la línea «Los ⟨Zᵢ⟩ sí toleran 1,024 disparos: el MLP queda a menos de 0.02 del AUC exacto», visible desde el principio. Notas: las de la antigua 21, sin «Tiempo objetivo», empezando con «[Anexo: usar solo si preguntan si esto funcionaría en un procesador cuántico real.]», con las mismas cifras (C4 21% y 16%; C5 74% y 72%). |
| **124** | La capa de parámetros fijos: estructura y papel | Diagrama de `real_amplitudes(12, reps=1)`: 12 R_Y(θ₁…θ₁₂), 11 CNOT en cadena (del qubit 10 al 11, …, del 0 al 1) y 12 R_Y(θ₁₃…θ₂₄); 24 ángulos de una distribución uniforme en [0, 2π) con semilla 42. Tres líneas: «Medir Zᵢ después de la capa = medir el observable W†ZᵢW sobre el estado codificado: la capa elige la base de medición.» · «Sin la capa, C4 daría ⟨Zᵢ⟩ = 0 para cualquier lesión: el mapa ZZ solo cambia fases.» · «En 10 sorteos de θ, la distancia a C1 varió entre 0.03 y 0.18 de AUC; ningún sorteo alcanzó a C1.» |
| **125** | Métricas de los circuitos | Tabla nativa (X13). Compuertas CX: el mapa de C4, 132 con conectividad completa y 239 en un chip de conectividad heavy-hex; el circuito completo, 143 y 294; el circuito que mide cada elemento del kernel, 262 y 537. Entrelazamiento de Meyer-Wallach (0 = sin entrelazar, 1 = máximo): mapa de C4, 0.96 en masas y 0.98 en calcificaciones; mapa de C5, 0.43 y 0.44; con la capa fija, en masas, 0.98 (C4) y 0.90 (C5). Concentración: la varianza de los valores del kernel se reduce aproximadamente a la mitad con cada qubit añadido. |
| **126** | Escala de los ángulos calibrada como el ancho del RBF | Tabla nativa (X15): c* = 0.018 (masas, C4) · 0.018 (masas, C5) · 0.019 (calcificaciones, C4) · 0.018 (calcificaciones, C5). Exceso de KTA, de c = 1 a c*: masas, C4 0.003 → 0.044 y C5 0.005 → 0.044 (RBF 0.049); calcificaciones, C4 0.006 → 0.145 y C5 0.007 → 0.146 (RBF 0.151). AUC de validación cruzada, de c = 1 a c*: masas C4 0.565 → 0.633 y C5 0.563 → 0.644 (C1 0.652); calcificaciones C4 0.640 → 0.740 y C5 0.667 → 0.747 (C1 0.742). Línea final: «Con c* el kernel coincide con el de un mapa sin el término xᵢxⱼ (correlación 0.99998): desaparece la concentración, pero también la interacción entre características. Ninguna ventaja frente a C1 es significativa.» |
| **127** | Tabla 11 · Usos del conjunto de prueba | Marco vacío para la tabla del reporte (mismo formato que los anexos 87–122, con el `data-label` «Tabla 11 · Usos del conjunto de prueba»). |
| **128** | Corrección por comparaciones múltiples | Tres líneas: «Con las 4 diferencias cuánticas frente a C1 del análisis principal, las cuatro siguen siendo significativas tras Holm.» · «Si se suman las 8 de las variantes de sensibilidad (dos repeticiones y k = 8), se mantienen C4 en masas y C4 y C5 en calcificaciones; C5 en masas deja de serlo (p ajustado 0.092).» · «Ninguna diferencia a favor de lo cuántico es significativa en ninguna familia.» |
| **129** | Tabla 15 · Diferencias de separabilidad con intervalos | Marco vacío, `data-label` «Tabla 15 · Diferencias de separabilidad en la familia de embeddings». |
| **130** | Tabla 16 · Separabilidad con vectores estandarizados | Marco vacío, `data-label` «Tabla 16 · Separabilidad con vectores estandarizados». |
| **131** | Tabla 17 · Diferencias en la familia de kernels | Marco vacío, `data-label` «Tabla 17 · Diferencias en la familia de kernels». |
| **132** | Objetivos específicos completos | Solo si no cupieron en la diapositiva 7: el texto completo de los seis. Si cupieron, no crees este anexo y el total queda en 131. |

- Los anexos pasan a ser 131 (o 132): el rótulo de cada anexo, «Anexo N / 122», pasa a «Anexo N / 131» (o 132). El número N de los anexos 1–122 no cambia.
- Los anexos 127, 129, 130 y 131 tienen el mismo formato que los anexos de tabla 87–122: el título, el marco vacío a todo lo disponible y el pie «Reporte técnico · Anexo N / total».

### 5.3 Índices (diapositivas 32, 33 y 34)
- **Índice de anexos:**
  - en **«Diseño del circuito»**: «124 · La capa de parámetros fijos» y «125 · Métricas de los circuitos»;
  - en **«Resultados»**: «126 · Escala calibrada de los ángulos», «128 · Comparaciones múltiples», «129 · Diferencias con intervalos», «130 · Vectores estandarizados» y «131 · Diferencias en kernels»;
  - en **«Diseño experimental»**: «127 · Usos del conjunto de prueba»;
  - en **«Alcance y limitaciones»**: «123 · Medir el kernel en hardware»;
  - en **«Planteamiento y respuesta»**: «132 · Objetivos específicos completos», si existe.
- **Índice de tablas:** cada entrada «Cuadro N · …» pasa a «Tabla M · …» con la correspondencia de 5.1. Añade «Tabla 11», «Tabla 15», «Tabla 16» y «Tabla 17», con sus anexos.
- El índice de figuras no cambia.

## 6. Comprobación final antes de exportar

- [ ] 31 diapositivas principales con «n / 31», los tres índices en 32–34, y anexos 1–131 (o 132), todos con «Anexo N / total».
- [ ] La agenda es la 2; sus seis bloques enlazan a 3, 8, 14, 27, 28 y 30; «Lo que sigue» lleva «06 · Trabajo futuro».
- [ ] La Dra. Winfield va primero en la portada, en «Gracias» y en las notas de la portada.
- [ ] La pregunta (diapositiva 6 y Anexo 10) dice «con capa de parámetros fijos»; en ninguna parte se llama «variacional» a la capa de C4 y C5, salvo el título de la portada.
- [ ] Diapositivas nuevas 4, 7, 8, 12, 15, 23 y 28 con las cifras exactas de este documento; las imágenes de las diapositivas 8 y 15 están incrustadas o en marcos vacíos con su nombre exacto.
- [ ] Ya no hay diapositiva principal sobre la medición en hardware; el Anexo 123 tiene el video de los disparos con su texto alternativo, que empieza «Video: 10 rondas reales de 1,024 disparos…».
- [ ] No queda la palabra «Cuadro» en ninguna diapositiva, nota ni índice.
- [ ] La esquina superior izquierda (unos 260 × 44 px) está libre en todas las diapositivas salvo la portada.
