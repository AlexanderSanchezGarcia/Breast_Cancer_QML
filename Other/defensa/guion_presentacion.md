# Guion de la presentación · TT 2026-B039

Presentación: martes 24 de noviembre de 2026, 16:00. Duración objetivo: **no más de 20 minutos** de exposición; para quedar dentro, en el ensayo conviene omitir varias frases ✂. Con todo el texto son 21:45; sin las frases ✂, unos 19:25. Corresponde al deck de la ronda 17: 30 diapositivas principales y 136 anexos.

## Cómo leer este guion

- El texto en bloque (`>`) es lo que se dice, en primera persona. No hay que memorizarlo palabra por palabra: lo importante son las cifras en **negritas** y el orden de las ideas.
- **[CLIC]** = flecha → (o espacio, o el control remoto). Cada uno revela el siguiente elemento de la diapositiva; el guion lo pone en el momento en que conviene decir lo que aparece. El número de clics de cada diapositiva es el del deck.
- **[▶ VIDEO]** = en las diapositivas con video, la primera flecha → reproduce el video; la siguiente avanza.
- ✂ marca una frase que se puede omitir si se va tarde.
- ① y ② son las dos partes de la pregunta; aparecen como insignias en las diapositivas de resultados.
- Desde la diapositiva 9, arriba a la derecha está el mapa del proceso con la estación actual en azul. No hace falta mencionarlo después de la 8.
- Cada diapositiva tiene su tiempo y el acumulado, medidos sobre este texto a 130 palabras por minuto con `Other/defensa/guion.py`. Los **puntos de control** sirven para saber, durante el ensayo, si se va bien de tiempo. Si en el ensayo hablas más rápido o más lento, ajusta con las frases ✂, no acelerando.

## Antes de empezar

- Abrir `Other/defensa/Defensa TT 2026-B039.html` en Chrome o Brave (cualquier navegador Chromium) y poner pantalla completa con la tecla **f**. Funciona sin internet: videos, figuras y fuentes van incrustados.
- Probar en esa misma computadora, con el proyector, al menos: un video, un número + Enter (por ejemplo **136** + Enter) y la tecla **I**.
- Tener a la mano el PDF (`Defensa TT 2026-B039.pdf`) por si falla el navegador. En el PDF no hay videos: se ve su último fotograma, que resume cada clip.
- Llevar impresa la tarjeta de preguntas del final de este guion.

---

## 01 · Contexto y pregunta

### 1 · Portada · 0:25 (0:25)

> Buenas tardes. Soy Miguel Alexander Sánchez García y presento el Trabajo Terminal 2026-B039, dirigido por la doctora Ana María Winfield Reyes y el doctor Jesús Yaljá Montiel Pérez. Les voy a mostrar qué pasa cuando se codifican características de mamografías en un circuito cuántico, y qué responde eso a la pregunta de investigación.

### 2 · Agenda · 0:10 (0:35)

> La presentación tiene seis partes: contexto y pregunta, método, resultados en dos ejes, separabilidad y clasificación, viabilidad, conclusiones y trabajo futuro.

### 3 · Detectar a tiempo cambia la supervivencia · 0:50 (1:25)

> **[CLIC]** El cáncer de mama sumó **2.3 millones** de casos nuevos en el mundo en 2022; en México causó **8,451** defunciones en 2024.
>
> **[CLIC]** Lo que más pesa es cuándo se detecta. Si sigue dentro de la mama, la supervivencia a cinco años supera el **99%**; si ya llegó a ganglios cercanos, baja a **87%**; con metástasis a distancia, a **33%**.
>
> **[CLIC]** La herramienta es la mamografía: con tamizaje regular, la mortalidad puede bajar hasta un 40%. Pero su lectura varía entre radiólogos, y por eso se desarrollan apoyos computacionales. Este trabajo no supone que lo cuántico sea mejor: pregunta si una codificación cuántica representa las lesiones de forma más separable, y lo mide.

### 4 · De dónde viene el problema · 0:40 (2:05)

> El problema tiene casi sesenta años; lo cuento en cinco etapas.
>
> **[CLIC]** Los sistemas CAD, desde 1967. ✂ En 2012 ya los usaba el 83% de los centros.
>
> **[CLIC]** La mamografía digital y sus bases públicas; en 2017, el CBIS-DDSM, que es la que uso.
>
> **[CLIC]** El aprendizaje automático y la radiómica, que mide cientos de características por imagen, como hago con PyRadiomics.
>
> **[CLIC]** El aprendizaje profundo, desde 2012.
>
> **[CLIC]** Y la computación cuántica, la más reciente. El antecedente directo en mamografía es Azevedo et al., de 2022.

### 5 · Estado del arte · 1:00 (3:05)

> ¿Qué se había hecho?
>
> **[CLIC]** El aprendizaje profundo ya clasifica mamografías con AUC alrededor de 0.9, pero sin circuitos cuánticos.
>
> **[CLIC]** Los trabajos cuánticos usan datos tabulares o imágenes sencillas, no mamografías.
>
> **[CLIC]** El único que aplica aprendizaje cuántico a la mamografía, Azevedo et al., no analiza la separabilidad ni separa masas y calcificaciones.
>
> **[CLIC]** Ninguno combina las cuatro cosas: un circuito de codificación, el CBIS-DDSM, un análisis explícito de la separabilidad y masas y calcificaciones por separado.
>
> **[CLIC]** Y es justo lo que Azevedo y sus coautores dejaron como trabajo futuro: separar masas y calcificaciones, otros conjuntos de datos, ver cómo quedan los datos en el espacio de Hilbert y otras codificaciones. Este trabajo parte de ahí. ✂ Los desempeños de la tabla no son comparables entre sí: la tabla ubica el trabajo, no lo compite.

### 6 · La pregunta de investigación · 0:50 (3:55)

> **[CLIC]** Esta es la pregunta de investigación. *(Pausa de dos o tres segundos para que la lean.)*
>
> **[CLIC]** Tiene dos partes, y las voy a marcar con estos números durante los resultados. La uno: si la transformación cuántica cambia qué tan separables son las lesiones benignas y malignas. La dos: si ese cambio se nota cuando la misma red neuronal clasifica sobre cada representación. Todo parte del mismo vector de características, para que la única diferencia sea la transformación. El objetivo es evaluar viabilidad, no superar a una red convolucional, y todo se hizo en simulación ideal. ✂ Digo “con capa de parámetros fijos” y no “variacional” porque esos parámetros no se entrenan: se sortean una vez.

### 7 · Objetivos · 0:20 (4:15)

> **[CLIC]** El objetivo general es analizar si las transformaciones cuánticas cambian la separabilidad y si ese cambio llega a la clasificación.
>
> **[CLIC]** Los específicos siguen el orden del trabajo: datos, representaciones, separabilidad, clasificador, relación entre ambas y viabilidad. Al final regreso a ellos para mostrar que se cumplieron.

**Punto de control: 4:15.**

---

## 02 · Método e idea

### 8 · El proceso del trabajo · 1:05 (5:20)

> **[▶ VIDEO]** Este es el camino completo. Partimos de **3,568 lesiones** de **1,566 pacientes** del CBIS-DDSM. Recortamos cada lesión a resolución original y le medimos **67 características radiómicas**. Nos quedamos con **12** y las convertimos en ángulos entre 0 y π, porque un circuito recibe ángulos de giro. Con ese vector construimos cinco representaciones, tres clásicas y dos cuánticas. En cada una medimos la separabilidad y entrenamos el mismo clasificador, y al final comparamos las dos cosas. Masas y calcificaciones recorren el camino por separado. Y el trabajo sigue la metodología CRISP-DM: cada estación pertenece a una de sus fases, de la comprensión de los datos a la evaluación; la pregunta es la primera fase y el reporte, la última. ✂ Arriba a la derecha de las siguientes diapositivas verán este camino, con la estación actual en azul.

### 9 · Con qué se trabajó · 0:35 (5:50)

> Así se ven las dos primeras estaciones del camino.
>
> **[CLIC]** Una mamografía completa tiene unos cinco mil por tres mil píxeles, demasiados para un circuito.
>
> **[CLIC]** Por eso se recorta la región de la lesión con la máscara del radiólogo, a resolución original: aquí, una masa y una calcificación de cada clase.
>
> **[CLIC]** De cada recorte se miden 67 características de forma, intensidad y textura, y de ellas se eligen 12, una por qubit.

### 10 · Cinco representaciones · 0:55 (6:45)

> Estas son las cinco representaciones del mismo vector. En azul, las clásicas. C1 es el vector sin transformar: la referencia. C2 es PCA lineal, que solo gira los datos.
>
> **[CLIC]** Es como girar una foto: lo que hay en ella no cambia. Por eso C2 es un control nulo; si una métrica premiara a C2 sobre C1, la métrica estaría mal. C3 es Kernel PCA con RBF, no lineal y clásico. En naranja y verde, las cuánticas: C4 con ZZFeatureMap y C5 con PauliFeatureMap, ambas seguidas de la misma capa de parámetros fijos. Mismo MLP, mismos hiperparámetros, misma semilla: la única variable es la transformación. ✂ Este código de color se mantiene en todas las gráficas.

### 11 · Un qubit es una flecha en una esfera · 1:00 (7:45)

> **[▶ VIDEO]** ¿Qué es un qubit? Se puede imaginar como una flecha dentro de un globo: arriba es 0, abajo es 1, y en medio hay infinitos estados. Hadamard lleva la flecha al ecuador, y luego la giramos un ángulo que depende de una característica de la lesión. Ahí está la diferencia entre C4 y C5: con el mismo ángulo, girando en Z la flecha se queda en el ecuador; girando en Y, sale de él.
>
> Con 12 qubits, el estado combina 2 a la 12, es decir **4,096** posibilidades. Y el bloque ZZ acopla los qubits por pares: el giro de cada par depende de sus dos características a la vez. Ese acoplamiento es el entrelazamiento. ✂ Por eso ya no basta una flecha por qubit: hay que usar las 4,096 dimensiones.

### 12 · El circuito · 1:00 (8:40)

> El circuito tiene tres partes. Lo que ven es el de C4; en C5 solo cambia el primer giro, que es en Y en lugar de en Z.
>
> **[CLIC]** El mapa de características pone cada número en un qubit y acopla cada par con una compuerta ZZ, que codifica su producto.
>
> **[CLIC]** La capa de parámetros fijos: giros en Y, una cadena de CNOT y otra fila de giros, con 24 ángulos sorteados una sola vez.
>
> **[CLIC]** Y la medición: 12 valores esperados, uno por qubit, que van al clasificador.
>
> **[CLIC]** ¿Por qué hace falta la capa? Sin ella no veríamos nada: el mapa ZZ solo cambia fases, y medir en Z no ve fases. ✂ Con los ángulos fijos, la capa no aprende: equivale a elegir en qué base medimos.

### 13 · Dos formas de leer el estado · 0:45 (9:25)

> **[▶ VIDEO]** Esta es la idea central. La tira es el estado real de una lesión del estudio: sus 4,096 componentes tienen todas la misma probabilidad; la información está en las fases. Ese estado se puede leer de dos formas. Una: comparar los estados completos de dos lesiones. Eso es el kernel; en este par da **0.0035**. Dos: resumir cada estado en 12 números, los valores esperados después de la capa fija, y dárselos al perceptrón. Es como describir una película con 12 fotogramas. ✂ En la Arquitectura B, θ no se entrena: los 12 valores se calculan una sola vez.

**Punto de control: 9:25.**

---

## 03 · Resultados

### 14 · ① El kernel cuántico se concentra · 1:05 (10:30)

> Primera parte de la pregunta: la separabilidad. El hallazgo central: el kernel cuántico se concentra; cada lesión se parece a sí misma y a casi nadie más. En las 200 lesiones de masas, la mediana del parecido entre lesiones distintas es **0.0022** con C4, contra **0.60** con el RBF clásico.
>
> **[▶ VIDEO]** ¿Por qué? Cada punto es el qubit de una lesión. Al sumar los acoplamientos ZZ, el qubit se entrelaza con los otros once y su flecha se encoge hacia el centro. Con C4 el entrelazamiento es casi máximo, **0.96** de 1; con C5, intermedio. Si cada qubit queda en el centro, dos lesiones distintas se ven casi ortogonales, y los valores que medimos casi no cambian de una lesión a otra. ✂ Además, en C4 cada qubit añadido reduce a la mitad la variación del parecido: con más qubits sería peor.

### 15 · ① Los kernels cuánticos no separan mejor · 0:50 (11:25)

> ¿Cuánto de la estructura de cada kernel se explica por benigno contra maligno? Eso mide el alineamiento, ya descontado el que darían etiquetas al azar. El RBF clásico llega a **0.049** en masas y **0.151** en calcificaciones; C4 y C5 quedan entre **0.003 y 0.007**: prácticamente cero.
>
> **[CLIC]** La segunda métrica es la diferencia geométrica g de Huang et al.: pregunta si el mapa cuántico tiene caminos que el clásico no puede trazar. Solo habría ventaja potencial si g se acercara a la raíz de N, unos **14** aquí. Observamos g entre **1.40 y 1.70**: casi un orden de magnitud por debajo. ✂ Y se mantiene en 20 submuestras y en todo el entrenamiento.

### 16 · ① Las representaciones tampoco separan mejor · 0:40 (12:05)

> La diapositiva anterior medía los kernels; esta mide los vectores que de verdad recibe el clasificador.
>
> **[CLIC]** En Davies-Bouldin, menor es mejor: en masas, C1 da **4.30**, C4 **5.90** y C5 **13.35**, que no se distingue de etiquetas al azar. En Fisher, mayor es mejor: C3 es el más alto en los dos subconjuntos y C4 el más bajo. En alineamiento lineal, C1 llega a 0.070 y 0.181, y las cuánticas quedan por debajo. ✂ Y C1 y C2 dan exactamente lo mismo, que es lo que debe pasar con el control nulo.

### 17 · ① t-SNE · 0:25 (12:30)

> Esto es solo una ayuda visual, no una métrica: el t-SNE aplana cada representación a dos dimensiones. En C1 las malignas, los círculos morados, tienden a agruparse hacia un extremo; en C5 quedan mezcladas. ✂ C2 se ve como C1 girada o reflejada, porque el PCA solo gira los datos.

**Punto de control: 12:30.**

### 18 · ② Cómo se lee una curva ROC · 0:50 (13:20)

> Segunda parte de la pregunta: ¿se nota al clasificar? Primero, cómo se lee una curva ROC.
>
> **[▶ VIDEO]** El MLP le da a cada lesión una probabilidad de ser maligna. Un umbral decide: a la derecha, se predice maligno. Al bajarlo detectamos más malignas, pero también marcamos más benignas. Cada umbral es un punto, y todos juntos forman la curva. El área bajo ella, el AUC, es la probabilidad de que una maligna al azar reciba una puntuación mayor que una benigna al azar: 1 es perfecto y 0.5 es el azar. Con C1, **0.651**; con C4 las clases se enciman y la curva se pega a la diagonal: **0.530**.

### 19 · ② El mismo MLP clasifica peor sobre los embeddings cuánticos · 0:40 (13:55)

> Ahora las cinco condiciones, en los dos subconjuntos.
>
> **[CLIC]** Primero las clásicas: C1, C2 y C3 casi se superponen; alrededor de 0.65 en masas y entre 0.76 y 0.79 en calcificaciones.
>
> **[CLIC]** Ahora las cuánticas. C4 y C5 quedan por debajo en los dos subconjuntos: de **0.07 a 0.14** de AUC menos que C1. En masas, C4 va casi sobre la diagonal. Las cuatro diferencias contra C1 son significativas; la de C2 contra C1 no lo es, como debe ser en un control nulo.

### 20 · ② Con árboles, bosques y boosting, tampoco · 0:45 (14:40)

> ¿Y si el problema fuera la red neuronal? Probamos cinco clasificadores de árboles sobre las mismas cinco representaciones, comparando siempre con el mismo clasificador.
>
> **[CLIC]** En masas, los ensambles leen mejor los valores esperados…
>
> **[CLIC]** …pero no alcanzan a C1.
>
> **[CLIC]** En total, **0 de 24** comparaciones a favor de C4 o C5.
>
> **[CLIC]** Hay una razón de fondo: C4 y C5 se calculan a partir de x, como una fotocopia se saca de un original, y una fotocopia no puede tener más información que el original. ✂ Un clasificador sí puede aprovechar mejor una forma que otra con datos finitos; por eso había que medirlo.

### 21 · ② La pérdida está en la lectura, no en la codificación · 0:55 (15:35)

> Entonces, ¿dónde se pierde la información? Comparamos las dos lecturas del mismo estado: una SVM sobre el kernel completo, el círculo relleno, y el MLP sobre los 12 valores esperados, el cuadro hueco.
>
> **[CLIC]** En C4, pasar del MLP a la SVM cuántica recupera **0.10** de AUC en masas y **0.13** en calcificaciones, y la deja prácticamente al nivel de la SVM clásica, la línea punteada. En C5 la recuperación es menor.
>
> **[CLIC]** Leído a través de su kernel, el estado cuántico iguala al clásico; resumido en 12 números, pierde información. Es la película completa contra 12 fotogramas. El cuello de botella está en la lectura, no en la codificación. Este análisis es exploratorio: no sustituye la comparación principal.

### 22 · ② ¿Y si se entrenan los parámetros θ? · 0:35 (16:10)

> ¿Y si los ángulos de la capa se entrenaran? Esa es la versión variacional en sentido estricto: un optimizador clásico ajusta los 24 ángulos junto con los pesos de la red. Lo medimos con gradientes exactos del simulador: mejora a lo sumo **0.05** de AUC, sin significancia, y nunca alcanza a C1. Entrenar no rescata la lectura de 12 valores. ✂ En simulación cuesta minutos; en un procesador real, cientos de horas.

### 23 · ① ② Resumen · 0:40 (16:50)

> Esta tabla junta las dos partes de la pregunta.
>
> **[CLIC]** En separabilidad, la mejor columna siempre la gana una condición clásica. La única celda que podría parecer cuántica, Fisher de C5 en masas, **0.668**, está empatada con C1, **0.669**. Al clasificar con el mismo MLP, C4 y C5 quedan por debajo.
>
> **[CLIC]** Y el QSVM, que usa el kernel completo, empata con la SVM clásica: **0.628** contra **0.649** en masas, y **0.759** contra **0.769** en calcificaciones. La información está en el estado; se pierde al leer 12 números.

**Punto de control: 16:50.**

### 24 · La ventaja cuántica sí existe · 1:10 (18:00)

> Que aquí no haya ventaja no significa que la ventaja cuántica no exista. Huang et al. mostraron cómo construirla: diseñaron etiquetas que siguen la geometría del circuito. ✂ Es como un examen redactado con el libro que estudió el circuito.
>
> **[CLIC]** Repetimos esa construcción con nuestras mismas lesiones y características, y la ventaja aparece: **0.998** contra **0.857** en masas…
>
> **[CLIC]** …y **0.994** contra **0.876** en calcificaciones, aun dejando que el lado clásico elija entre 16 modelos. El método sí detecta una ventaja cuando existe.
>
> **[CLIC]** ¿Por qué no se usa siempre? Porque en un problema real las etiquetas no se eligen: las define el diagnóstico. Las diseñadas se construyen con el propio kernel, así que la ventaja está asegurada. ✂ Y ese mismo kernel, con las etiquetas reales, pierde: 0.566 contra 0.677 en masas.
>
> **[CLIC]** La pregunta deja de ser si la ventaja existe y pasa a ser si el diagnóstico es una de esas tareas.

### 25 · La ventaja aparece cuando la tarea sigue la geometría del circuito · 0:55 (18:55)

> **[▶ VIDEO]** Para responderlo, mezclamos las dos tareas: α es la fracción de lesiones que toma la etiqueta diseñada; el resto conserva su diagnóstico real. Con α = 0, el diagnóstico real, el clásico va delante. La ventaja cuántica aparece a partir de **α = 0.4** con el kernel proyectado, y entre 0.5 y 0.7 con los demás, y llega a **+0.14** de AUC con la tarea diseñada, incluso contra XGBoost. Dos lecturas: el protocolo sí detecta la ventaja cuando existe, y el diagnóstico benigno o maligno, con estas características, está en el extremo opuesto. ✂ El kernel con la g más grande cruza antes y gana más, que es lo que predice la teoría. Las etiquetas intermedias son artificiales: son un instrumento de medida, no una tarea clínica.

**Punto de control: 18:55.**

---

## 04 · Viabilidad · 05 · Conclusiones · 06 · Trabajo futuro

### 26 · Costos computacionales · 0:50 (19:45)

> **[CLIC]** ¿Cuánto costó simular? Con 12 qubits, poco; todo se ejecutó en esta laptop. La transformación clásica tarda **0.2 segundos**; el kernel de 200 lesiones, **1.5 segundos** con el atajo de la simulación, y el embedding cuántico, unos **14 segundos**. ✂ El eje es logarítmico.
>
> **[CLIC]** Calcular el kernel como en un procesador real, un circuito por par, llevaría **46 minutos**.
>
> **[CLIC]** Y entrenar θ por parameter-shift costaría unas **191 horas** por mapa: ocho días. Por eso θ quedó fijo: la Arquitectura B es unas **1,900 veces** más barata.
>
> **[CLIC]** ✂ Además, cada qubit extra casi duplica el costo: un estado tarda 2.9 milisegundos con 12 qubits y 75 segundos con 28.

### 27 · Hallazgos · 0:35 (20:20)

> Si se llevan tres cosas, que sean estas.
>
> **[CLIC]** Primera, del objetivo tres: con las etiquetas reales no hubo mejor separabilidad, y la razón es medible: el kernel se concentra.
>
> **[CLIC]** Segunda, de los objetivos cuatro y cinco: el estado cuántico sí guarda la información; lo que la pierde es leer solo 12 números.
>
> **[CLIC]** Tercera, ya fuera de los objetivos: la ventaja existe, y el método la detecta cuando la tarea sigue la geometría del circuito; esta tarea no la sigue.

### 28 · Los seis objetivos se cumplieron · 0:50 (21:10)

> Respondo la pregunta. **Uno**: la codificación cuántica no aumentó la separabilidad en ninguna métrica. **Dos**: y al clasificar quedó por debajo. Los seis objetivos se cumplieron; el objetivo era medir, no ganar.
>
> **[CLIC]** General: sin mayor separabilidad, y de 0.07 a 0.14 menos de AUC.
> **[CLIC]** Uno: el pipeline, sin fuga entre pacientes.
> **[CLIC]** Dos: cinco representaciones del mismo vector.
> **[CLIC]** Tres: métricas de kernel y geométricas, todas sin ventaja cuántica.
> **[CLIC]** Cuatro: el mismo MLP en las cinco.
> **[CLIC]** Cinco: separabilidad y clasificación ordenan igual las condiciones.
> **[CLIC]** Seis: simular es viable; medir el kernel en hardware, no.
>
> Y el método sí detecta una ventaja cuando existe, como vimos con las etiquetas diseñadas.

**Punto de control: 21:10.**

### 29 · Lo que sigue · 0:35 (21:45)

> Cada limitación abre una línea de trabajo.
> **[CLIC]** En la codificación: mapas que no se concentren sin perder la interacción.
> **[CLIC]** En la lectura: leer del estado más que 12 valores.
> **[CLIC]** En hardware: simular con el ruido de un dispositivo real y medir una muestra pequeña en uno. ✂ Con 200 lesiones, una matriz de kernel exige 19,900 circuitos.
> **[CLIC]** Y en datos: repetir el estudio con mamografía digital con escala física y validación externa.

### 30 · Gracias · 0:00 (21:45)

> Muchas gracias por su atención.

*(Quedarse en esta diapositiva y esperar la primera pregunta.)*

---

## Si se va tarde

En orden, lo primero que se puede quitar:
1. Las frases marcadas con ✂ (unos 141 s en total).
2. En la 4, decir solo el nombre de cada etapa al hacer clic y la frase de Azevedo.
3. En la 5, leer solo la fila de “Este trabajo” y el recuadro de Azevedo.
4. En la 16, decir solo Davies-Bouldin.
5. En la 28, no leer las filas: decir la respuesta, avanzar los siete clics seguidos y cerrar con la última frase.

Nunca recortar: la pregunta (6), la concentración (14), el 0 de 24 (20), la lectura (21), la ventaja construida (24) y la respuesta (28).

---

## Preguntas y respuestas

### Cómo moverse

- **I** lleva al **índice de anexos**, ordenado por tema; volver a pulsar **I** pasa al de figuras y luego al de tablas.
- **Número + Enter** va directo a ese anexo, desde cualquier diapositiva (por ejemplo, **136** + Enter).
- **↩ Índice**, abajo al centro de cada anexo, regresa al índice de su grupo; el botón de arriba a la izquierda de cada diapositiva principal regresa a la agenda.
- Si un sinodal pide “la figura 6.2.3” o “la tabla 13” del reporte, ir al índice de figuras o de tablas: cada entrada dice el número del reporte y su anexo.

### Cómo responder

1. La respuesta en una frase.
2. La evidencia: “lo medimos en…”, y mostrar el anexo si ayuda.
3. Cerrar con la consecuencia para la pregunta de investigación.

Si algo no se midió, decirlo: “Eso no lo medí; lo que sí medí es…”.

### Tarjeta de preguntas probables

| Pregunta | Respuesta corta | Anexo |
|---|---|---|
| ¿Qué aporta el trabajo si no hubo ventaja? | El objetivo era medir viabilidad, y la medición es informativa porque el método podía detectar una ventaja: con etiquetas diseñadas, 0.998 contra 0.857. La conclusión resiste θ, k, reps, semillas, clasificadores, muestra y folds. | **45** |
| ¿Por qué no una CNN? | Un circuito de 12 qubits recibe 12 números, no una imagen de ~5,037 × 2,960 px. Redimensionar a 224 × 224 destruye las medidas de tamaño, que están entre las más discriminativas. La pregunta es sobre la codificación, no sobre ganarle a una CNN. | **46** |
| ¿Por qué θ fijo? | Justicia: C2 y C3 no ven las etiquetas y un θ entrenado sí. Pregunta: se mide la codificación, no un modelo entrenado. Costo: por parameter-shift, 22.4 h a k = 8 y 2,689 h a k = 16 por condición. | **11** |
| ¿Y si se entrenaba θ? | Lo medimos (X8): gana de 0.00 a 0.04 en prueba, sin significancia, y sigue debajo de C1. C4 y C5 son funciones de las mismas 12 características: no pueden saber más que ellas. | **12** |
| ¿Por qué la sensibilidad es tan baja? ¿Y las matrices de confusión? | Con el umbral común de 0.5, en masas ninguna condición pasa de 0.52 de sensibilidad y C4 deja pasar 91 de 147 malignas; en calcificaciones las clásicas detectan del 78 al 84%. El umbral no se ajustó a propósito: el mismo para las cinco, y con la pérdida ponderada 0.5 es el punto neutro. La comparación justa es el AUC, que no depende del umbral. | **136** |
| ¿Por qué solo simulación? | La pregunta es si la codificación ayuda en condiciones ideales. El ruido solo empeora: si no hay ventaja sin ruido, no la habrá con ruido. Además, el kernel concentrado sería inmedible en hardware. | **7** |
| ¿Funcionaría en un procesador cuántico real? | Los valores esperados sí: con 1,024 disparos el MLP queda a menos de 0.02 del AUC exacto. El kernel no: una matriz de 200 lesiones son 19,900 circuitos, y por la concentración se leerían como cero entre el 16 y el 74% de los valores. | **123** |
| ¿Por qué 12 qubits? ¿Y con 8? | Por costo y para incluir varias familias de características. Con 8 baja la concentración, pero lo clásico sigue delante; la conclusión es la misma. | **15** |
| ¿La conclusión depende de la escala c = 1? | No. Con c = 0.02 el kernel es idéntico al de un mapa sin el término de interacción; con la escala calibrada como el ancho del RBF desaparece la concentración y lo cuántico alcanza a C1, sin superarlo. | **34**, **126** |
| ¿Por qué solo 200 lesiones en la separabilidad? | Por el costo del protocolo físico: 19,900 circuitos por matriz, contra 0.87 a 1.19 millones con todo el entrenamiento. Se comprobó en 20 submuestras y en todo el entrenamiento: el RBF va delante en el 100%. | **20** |
| ¿Hubo fuga de información? ¿Cuántas veces se usó la prueba? | No hubo fuga: particiones por paciente, parada temprana con pacientes del entrenamiento, y cada modelo se evaluó una sola vez en prueba. Con Holm se mantienen las diferencias de C4 en masas y de C4 y C5 en calcificaciones; ninguna diferencia a favor de lo cuántico es significativa. | **23**, **127**, **128** |
| ¿Las intensidades no calibradas meten el digitalizador? | Es una limitación declarada; en masas lideran características de intensidad. Pero las cinco condiciones reciben el mismo vector: un sesgo, si existe, las afecta por igual. | **47** |
| ¿Cuánto se pierde con 12 de 67? | De 0.015 a 0.042 de AUC con clasificadores clásicos. Las cinco condiciones usan las mismas 12, y con las 67 tampoco hay ventaja cuántica. | **48** |
| ¿Se generaliza? | Es un solo conjunto, sin escala física. La conclusión vale para estas etiquetas, estas características y estas familias de kernels; otros datos y codificaciones son trabajo futuro. | **49** |
| ¿Cuándo valdría la pena el hardware? | Cuando se cumplan tres cosas a la vez: etiquetas que sigan la geometría del circuito, un kernel que no se concentre y una codificación difícil de simular. Aquí falla la primera. | **50** |
| ¿Por qué las masas salen peor que las calcificaciones? | Depende de la representación: con los descriptores del radiólogo las masas son más separables (0.872 contra 0.825); con radiómica, al revés (0.693 contra 0.800). Por eso son dos problemas independientes. | **35** |
| ¿Un QSVM lo haría mejor? | Empata con la SVM clásica (−0.02 y −0.01, sin diferencia significativa) y supera al MLP en 0.10 y 0.13. La información está en el estado; se pierde al leer 12 números. | **30** |
| ¿Se buscó la ventaja de forma justa? | Sí: la misma búsqueda anidada en los dos lados. Con etiquetas reales, ningún kernel cuántico supera a los clásicos. | **31** |
| ¿Por qué 5 folds? | Es el mayor número que mantiene equilibradas las clases por fold, porque los pacientes no se pueden partir. Con 3 folds la conclusión es la misma. | **21** |
| ¿Para qué sirve C2? | Es un control nulo: rotar no cambia la información. Si una métrica distinguiera C2 de C1, la métrica estaría mal; dan exactamente lo mismo. | **19** |
| ¿Qué metodología siguió? | CRISP-DM: comprensión de los datos (M1), preparación (M2 a M4), modelado (M5 y M7) y evaluación (M6 y M8); la pregunta es la comprensión del negocio y el reporte, el despliegue. | **120** |
| ¿Por qué el objetivo general no nombra ZZFeatureMap y PauliFeatureMap, como el reporte? | Es una síntesis para la presentación, por observación de la directora. El alcance es el mismo: las dos transformaciones son C4 y C5, y el reporte (§1.4) las nombra. | §1.4 |
| ¿Por qué se entrelaza tanto el circuito? | El mapa de C4 deja los qubits casi máximamente entrelazados (0.96 de 1) y cada qubit casi en el centro de la esfera de Bloch; por eso los estados de dos lesiones se ven casi ortogonales. | **125**, **133** |
| Preguntas de fundamentos (qubit, entrelazamiento, feature map, kernel, medición, AUC) | Grupo “Fundamentos” del índice de anexos. | **2–6, 8** |
| Preguntas de fórmulas | Grupo “Fórmulas” del índice de anexos. | **38–44** |
