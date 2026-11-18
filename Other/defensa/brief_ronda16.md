# Ronda 16 · «Defensa TT 2026-B039»: textos más grandes, las diapositivas 8 y 9 intercambiadas, el circuito identificado y las matrices de confusión

Siete cambios sobre el export de la ronda 15. La parte principal sigue con **30 diapositivas**. Los anexos pasan de 135 a **136**: hay uno nuevo al final con las matrices de confusión.

Las reglas de las rondas anteriores siguen vigentes:
- **No inventes ni redondees cifras.** Todas salen de este documento.
- **No cambies el texto alternativo de ninguna imagen de video.** Dos videos cambian de tamaño o de lugar en esta ronda: el del proceso (la 9 pasa a ser la 8) y el del entrelazamiento (diapositiva 14). Los dos deben conservar **exactamente** su texto alternativo:
  - «Video del proceso: CBIS-DDSM, recorte, 67 características, 12 ángulos, cinco rep…» (tal como está);
  - «Video: el entrelazamiento lleva el qubit de cada lesión al centro de la esfera e…» (tal como está).

**Mapa del proceso, arriba a la derecha.** Las miniaturas del proceso que hoy están arriba a la derecha (imágenes con texto alternativo «Mapa del proceso: …», en las diapositivas 10, 16, 17, 19, 23 y 28 y en el Anexo 24) **se quitan**. Las pondrá un script después del export, en negro y con la estación actual en azul, en todas las diapositivas desde la de datos. Lo que se te pide:
- **Borra esas siete imágenes.**
- **Deja libre la franja superior derecha**, de x = 1040 a 1800 y de y = 0 a 105, en todas las diapositivas de la 9 a la 29 y en el Anexo 24. Hoy ya está libre; solo no pongas nada nuevo ahí.

---

## 1 · Diapositiva 7 · Objetivos: texto más grande

- **Objetivo general:** de 25 a **29 px**.
- **Los seis objetivos específicos:** de 22 a **26 px**, tanto el texto como el código «OE-n».
- Para que quepa:
  - reduce el espacio vertical entre el recuadro del objetivo general y la cuadrícula;
  - deja que cada renglón de la cuadrícula crezca lo necesario;
  - baja la nota «Versión resumida de los objetivos específicos; texto completo en el reporte y en el Anexo 132.» justo encima del pie, a 16 px.
- Nada se encima ni se sale de la diapositiva. Textos y notas, igual.

## 2 · Las diapositivas 8 y 9 se intercambian

La del proceso (hoy la 9) va **antes** y la de los datos (hoy la 8) va **después**: las imágenes de los datos ilustran las dos primeras estaciones del proceso.

### 8 nueva · Del mamograma a la comparación: el proceso del trabajo (hoy la 9)

- Etiqueta «02 · Método» y título, igual.
- **Video más grande.** Ocupa todo el espacio entre el título y el pie: 16:9, centrado, de unos **1,400 × 788 px**. Hoy mide 1,160 × 652.
- Texto alternativo intacto.
- **Notas.** Cambia el tiempo acumulado y añade una frase al final, antes del corchete del video:
  - «Tiempo objetivo: 0:50 (acumulado 5:35).»
  - El texto actual se queda igual.
  - Al final: «Arriba a la derecha de las siguientes diapositivas va a aparecer este mismo camino, con la estación en la que vamos en azul.»
  - Luego, como hoy: «[El video arranca con un clic sobre él.]»

### 9 nueva · Con qué se trabajó: de la mamografía a 12 números (hoy la 8)

- Etiqueta «02 · Datos» y título, igual.
- **Imágenes más destacadas:**
  - **Mamografía completa, a la izquierda.** Un poco más grande: unos 520 px de alto, sin pasar de ahí, porque la imagen fuente mide 381 × 387 y se vería borrosa. Va sobre una tarjeta (fondo `#F3F4FB`, borde de 1 px `#DCDFEE`, esquinas de 12 px, 16 px de margen interior), con su pie debajo, igual que hoy.
  - **Los cuatro recortes, a la derecha.** Más grandes: cuadrícula de 2 × 2 con cada recorte de unos **300 px de alto** (hoy 190). Cada uno va sobre su tarjeta, con el mismo estilo de la mamografía.
  - **Rótulos de los recortes**, en 20 px, seminegrita y del color de su clase, como en el t-SNE: «Masa benigna» y «Calcificación benigna» en verde `#1A9E77`; «Masa maligna» y «Calcificación maligna» en morado `#7B4EC3`.
  - El pie del grupo se queda: «Región de interés recortada a resolución original; en rojo, el contorno de la máscara».
- **Franja de cifras.** Las tres cifras bajan y se compactan para dar sitio a las imágenes, en una sola fila justo encima del pie. Los textos no cambian.
- Pasos, igual: 1) mamografía; 2) recortes; 3) cifras.
- **Notas.** Cambian el tiempo y la primera frase:
  - antes: «Tiempo objetivo: 0:35 (acumulado 5:20). Así se ven los datos. Una mamografía completa…»
  - ahora: «Tiempo objetivo: 0:35 (acumulado 6:10). Así se ven las dos primeras estaciones del camino. Una mamografía completa…»
  - El resto, igual.

## 3 · Diapositiva 12 · El circuito: decir que es el de C4

El circuito dibujado es el de **C4** (`zz_feature_map`): Hadamard, P(2xᵢ) y los bloques ZZ. Hoy no lo dice.

- **Rótulo del bloque naranja.** Hoy dice «Mapa de características»; pasa a «Mapa de características de **C4** (ZZFeatureMap)». «C4» va en el naranja de C4, `#E8622C`.
- **Pie del bloque**, que hoy empieza «C5: RY(2xᵢ) en lugar de P(2xᵢ)…»: pasa a empezar con «En C5 (PauliFeatureMap Y + ZZ) cambia solo el primer giro:». Después sigue igual: «RY(2xᵢ) en lugar de P(2xᵢ) · ZZ con fase 2(π − xᵢ)(π − xⱼ)…». «C5» va en el verde de C5, `#1A9E77`.
- Lo demás, igual: la capa de parámetros fijos, la medición, las dos tarjetas de abajo y «4 qubits ilustrativos; en el trabajo son 12».
- **Notas.** Después de «El circuito tiene tres partes.», añade: «Lo que ven es el circuito de C4; en C5 solo cambia el primer giro, que es en Y en lugar de en Z.» El resto, igual.

## 4 · Diapositiva 14 · Sin el mapa de calor

El mapa de calor «RBF clásico / Kernel cuántico C4» de la derecha **se quita**, junto con su pie («Parecido entre 40 lesiones de masas: …»). Ya está en el **Anexo 135**: es el último fotograma de su video.

- **Título, etiqueta y recuadro de abajo**, igual. El recuadro dice «Qubits casi en el centro → estados casi ortogonales…».
- **Video del entrelazamiento**, a la izquierda: más grande, unos **1,120 × 630 px**. Texto alternativo intacto.
- **Derecha:** las tres cifras, «0.96 · 0.43», «0.05 · 0.69» y «÷2 por qubit», en columna y centradas en vertical respecto del video. Cada cifra va a 34 px y su explicación a 18 px. Las cifras y los textos no cambian.
- **Notas.** Sustituye el comienzo:
  - antes: «Tiempo objetivo: 1:20 (acumulado 11:10). Este es el hallazgo central de separabilidad y su causa. A la derecha, el parecido entre 40 lesiones: con el kernel clásico hay toda una gama de parecidos; con el cuántico solo queda la diagonal, cada lesión se parece a sí misma y a casi nadie más. Eso se llama concentración del kernel. ¿Por qué ocurre?»
  - ahora: «Tiempo objetivo: 1:20 (acumulado 11:10). Este es el hallazgo central de separabilidad y su causa. El kernel cuántico se concentra: cada lesión se parece a sí misma y a casi nadie más. En las 200 lesiones de masas del análisis, la mediana del parecido entre lesiones distintas es 0.0022 con C4, frente a 0.60 con el RBF clásico. ¿Por qué ocurre?»
  - Lo que sigue, desde «[Clic: animación.]», igual.
  - Al final, dentro del corchete de referencias, añade: «Por el mapa de parecido entre 40 lesiones: Anexo 135, al final del video.»

## 5 · Diapositiva 28 · Los seis objetivos se cumplieron

- **Se quita la cita de abajo**, «Un resultado negativo, medido con rigor, es evidencia de viabilidad».
- **Tabla más grande**, usando el espacio que deja la cita:
  - texto de las celdas, de 16 a **22 px**;
  - encabezados («Objetivo», «Estado», «Evidencia»), a 18 px y en seminegrita;
  - las marcas «✓ Cumplido», a 18 px.
- La frase de arriba y los textos de la tabla no cambian. Nada se encima ni se sale.
- **Notas.** Quita la última frase, «Un resultado negativo, medido con rigor, es evidencia de viabilidad.». Las notas terminan en «…como vimos con las etiquetas diseñadas.» Lo demás, igual.

## 6 · Anexo 136 nuevo · Matrices de confusión (al final, después del 135)

Va al final de todo, después del Anexo 135 «La concentración al subir la escala de los ángulos». Así no cambia la numeración de los demás.

- **Etiqueta:** «Anexo 136». **Título y `data-label`:** «Matrices de confusión en prueba».
- **Composición.** Dos filas de cinco matrices de 2 × 2, una por condición, dibujadas de forma nativa:
  - fila 1: **Masas**, con 231 benignas y 147 malignas;
  - fila 2: **Calcificaciones**, con 197 benignas y 129 malignas.
  - Encima de cada columna, «C1» … «C5» con su punto de color: C1 `#2D4DF2`, C2 `#6F86F6`, C3 `#A9B7FA`, C4 `#E8622C` y C5 `#1A9E77`.
  - Leyenda arriba, en pequeño: «filas: clase real · columnas: clase predicha · B = benigna, M = maligna».
- **Cada matriz:**
  - **Rótulos.** Filas «B real» y «M real»; columnas «B pred.» y «M pred.».
  - **Celdas.** El número grande (JetBrains Mono, unos 26 px) y, debajo y en pequeño, el porcentaje de su fila.
  - **Fondo.** Los aciertos (VN arriba a la izquierda, VP abajo a la derecha) llevan el color de la condición al 18 % de opacidad; los errores (FP y FN), fondo `#F3F4FB`.
  - **Debajo de la matriz**, en una línea: «sens. 0.503 · esp. 0.723».
- **Cifras exactas.** Cada celda lleva el número y, entre paréntesis, el porcentaje de su fila:

| | Condición | VN (B real, B pred.) | FP (B real, M pred.) | FN (M real, B pred.) | VP (M real, M pred.) | Sensibilidad | Especificidad |
|---|---|---|---|---|---|---|---|
| Masas | C1 | 167 (72%) | 64 (28%) | 73 (50%) | 74 (50%) | 0.503 | 0.723 |
| Masas | C2 | 157 (68%) | 74 (32%) | 71 (48%) | 76 (52%) | 0.517 | 0.680 |
| Masas | C3 | 154 (67%) | 77 (33%) | 72 (49%) | 75 (51%) | 0.510 | 0.667 |
| Masas | C4 | 144 (62%) | 87 (38%) | 91 (62%) | 56 (38%) | 0.381 | 0.623 |
| Masas | C5 | 148 (64%) | 83 (36%) | 79 (54%) | 68 (46%) | 0.463 | 0.641 |
| Calcificaciones | C1 | 109 (55%) | 88 (45%) | 21 (16%) | 108 (84%) | 0.837 | 0.553 |
| Calcificaciones | C2 | 125 (63%) | 72 (37%) | 28 (22%) | 101 (78%) | 0.783 | 0.635 |
| Calcificaciones | C3 | 107 (54%) | 90 (46%) | 23 (18%) | 106 (82%) | 0.822 | 0.543 |
| Calcificaciones | C4 | 133 (68%) | 64 (32%) | 64 (50%) | 65 (50%) | 0.504 | 0.675 |
| Calcificaciones | C5 | 95 (48%) | 102 (52%) | 38 (29%) | 91 (71%) | 0.705 | 0.482 |

- **Pie,** en pequeño: «MLP del M7 sobre el conjunto de prueba oficial (378 masas, 326 calcificaciones), con el mismo umbral de 0.5 en las cinco condiciones. Sensibilidad = VP / (VP + FN); especificidad = VN / (VN + FP). Cuadran con las métricas del Anexo 25.»
- **Notas:**
  «[Anexo: usar si preguntan por las matrices de confusión, la sensibilidad o los falsos negativos.] Cada matriz cuenta cuántas lesiones de cada clase real cayeron en cada clase predicha, en el conjunto de prueba y con el umbral de 0.5. La AUC, que es la métrica principal, no depende del umbral; la matriz sí. Tres cosas. Primera: en masas, con este umbral ningún modelo pasa de 0.52 de sensibilidad, y C4 baja a 0.38: deja pasar 91 de las 147 malignas. Segunda: en calcificaciones, las representaciones clásicas detectan entre el 78 y el 84% de las malignas; C4 detecta la mitad, 65 de 129, y C5 sube a 0.71 de sensibilidad a cambio de la especificidad más baja, 0.48. Tercera: el umbral no se ajustó, a propósito. Es el mismo para las cinco condiciones para compararlas con el mismo protocolo, y con la pérdida ponderada por clase 0.5 es el punto neutro. Un sistema de prediagnóstico real elegiría el umbral para tener alta sensibilidad, y esa elección se hace sobre la curva ROC, donde lo clásico también va delante.»

### Numeración y referencias

- **Etiquetas de los anexos.** En todos, «Anexo N / 135» pasa a «Anexo N / 136».
- **Índice de anexos**, grupo «Resultados». Después de «135 · Concentración y escala de los ángulos», añade: «136 · Matrices de confusión».
- **Notas del Anexo 25** («Todas las métricas de clasificación, en prueba»). Al final, añade: «Las matrices de confusión de las que salen precisión, sensibilidad y exactitud están en el Anexo 136.»
- **Notas de la diapositiva 19** («El mismo MLP clasifica peor…»). Al final, añade: «[Si preguntan por las matrices de confusión, la sensibilidad o los falsos negativos: Anexo 136.]»

## 7 · Comprobación final

- [ ] La parte principal tiene 30 diapositivas; la 8 es «Del mamograma a la comparación…» y la 9 «Con qué se trabajó…».
- [ ] Ya no hay imágenes con texto alternativo «Mapa del proceso…». La franja superior derecha de las diapositivas 9 a 29 y del Anexo 24 está libre.
- [ ] Los textos alternativos de los videos del proceso y del entrelazamiento están intactos.
- [ ] La diapositiva 7 tiene el objetivo general a 29 px y los específicos a 26 px, sin desbordes.
- [ ] La diapositiva 12 dice «Mapa de características de C4 (ZZFeatureMap)».
- [ ] La diapositiva 14 ya no tiene el mapa de calor ni su pie.
- [ ] La diapositiva 28 ya no tiene la cita ni la frase «Un resultado negativo…» en sus notas, y su tabla está a 22 px.
- [ ] El Anexo 136 tiene exactamente las cifras de la tabla de la sección 6, y todos los anexos dicen «/ 136».
