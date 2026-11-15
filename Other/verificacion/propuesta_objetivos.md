# Propuesta de objetivos reescritos (para revisión del autor)

**No está aplicada en el reporte.** Responde a la nota de Yaljá en la p. 27 («Revisar cómo se redactan objetivos y reescribirlos») y a lo que dijo en la presentación: el general es demasiado largo, los específicos también, y **el último y el penúltimo (OE-5 y OE-6) siguen siendo válidos**. Incorpora además su nota B1 (p. 24): «con capa de parámetros fijos» en lugar de «variacionales».

## Criterios de redacción

1. **Un solo verbo en infinitivo** por objetivo, que diga una acción verificable: construir, implementar, cuantificar, entrenar, evaluar, analizar.
2. **Qué + cómo + para qué.** El general responde a las tres en una sola oración. Los específicos dicen qué se hace y sobre qué, y el «cómo» solo cuando define el objetivo.
3. **Sin detalles de método.** Los nombres de funciones, los parámetros, el escalado o la validación cruzada van en el capítulo 5. Si un detalle cambia, el objetivo no debería cambiar con él.
4. **Los específicos suman el general.** Cada uno corresponde a una etapa (datos → representaciones → separabilidad → clasificación → relación → viabilidad), y entre todos cubren lo que promete el general.
5. **Mismo alcance que D-041.** Nada se pierde: cada elemento que sale de un objetivo queda en otro o en el capítulo 5 (ver la tabla del final).

## Objetivo general

**Actual (≈110 palabras):**
> Analizar el efecto de las transformaciones cuánticas variacionales implementadas mediante *ZZFeatureMap* y *PauliFeatureMap* en Qiskit, sobre características radiómicas extraídas de imágenes mamográficas del dataset CBIS-DDSM, en la separabilidad de clases benigno/maligno, cuantificando dicha separabilidad mediante *kernel-target alignment*, *geometric difference* respecto a kernels clásicos de referencia, índice de Davies-Bouldin y razón de Fisher, comparando contra representaciones clásicas de referencia (sin transformación, PCA lineal y Kernel PCA con kernel RBF) construidas a partir del mismo vector de características seleccionadas y escaladas, e integrando todas las representaciones resultantes como entrada de un mismo clasificador MLP para determinar si las diferencias en separabilidad se reflejan en la capacidad de clasificación binaria.

**Propuesta (≈55 palabras):**
> Analizar el efecto de dos transformaciones cuánticas con capa de parámetros fijos, basadas en *ZZFeatureMap* y *PauliFeatureMap*, sobre la separabilidad benigno/maligno de características radiómicas de mamografías del CBIS-DDSM, en comparación con representaciones clásicas construidas a partir del mismo vector de características, para determinar si las diferencias de separabilidad se reflejan en la clasificación de un mismo clasificador neuronal.

- **Qué:** el efecto de dos transformaciones cuánticas sobre la separabilidad. **Cómo:** comparándolas con representaciones clásicas del mismo vector. **Para qué:** saber si las diferencias llegan a la clasificación.
- Las métricas pasan al OE-3, las representaciones clásicas al OE-2 y el MLP al OE-4.
- **Alternativa**, si los directores prefieren conservar la palabra del título: «…de dos transformaciones cuánticas variacionales, con los parámetros de la capa variacional fijos, basadas en…».

## Objetivos específicos

| | Actual | Propuesta |
|---|---|---|
| **OE-1** | Construir un *pipeline* de preprocesamiento sobre el dataset CBIS-DDSM que comprenda la lectura de imágenes en formato DICOM, el recorte de la región de interés (ROI) a resolución original, la extracción de un vector de características radiómicas mediante PyRadiomics y la selección de las *k* características más discriminativas mediante SelectKBest con escalado angular al rango [0, π], diferenciando el procesamiento de casos de masas y calcificaciones como subproblemas independientes. *(≈65 palabras)* | Construir un *pipeline* que obtenga, a partir de cada mamografía DICOM del CBIS-DDSM y de su máscara, un vector de *k* características radiómicas seleccionadas y escaladas a ángulos, procesando masas y calcificaciones como subproblemas independientes. *(≈35)* |
| **OE-2** | Implementar las cinco condiciones de transformación del experimento sobre el mismo vector de entrada: (a) sin transformación, como referencia sin procesar; (b) PCA lineal, como referencia lineal; (c) Kernel PCA con kernel RBF, como referencia no lineal; (d) circuito cuántico variacional con *ZZFeatureMap*, implementado en Qiskit Aer con una capa variacional RealAmplitudes de parámetros fijos; y (e) circuito cuántico variacional con *PauliFeatureMap* con los términos Y y ZZ, con la misma capa variacional, asegurando que todas las condiciones produzcan vectores de representación de dimensión *k* como entrada al clasificador MLP. *(≈95)* | Implementar cinco representaciones del mismo vector de entrada, todas de dimensión *k*: tres clásicas (sin transformación, PCA lineal y Kernel PCA con kernel RBF) y dos cuánticas simuladas en Qiskit (*ZZFeatureMap* y *PauliFeatureMap* con términos Y y ZZ, seguidas de una misma capa RealAmplitudes de parámetros fijos). *(≈50)* |
| **OE-3** | Analizar y comparar la separabilidad de clases benigno/maligno en los espacios de representación generados por las cinco condiciones experimentales mediante: *kernel-target alignment* (KTA) respecto al kernel ideal de clasificación; *geometric difference* entre el kernel cuántico y un conjunto de kernels clásicos de referencia, como indicador de si el espacio cuántico induce una geometría que los métodos clásicos no reproducen; índice de Davies-Bouldin, como medida de compacidad y separación de los grupos; y razón de Fisher, como cociente de la dispersión entre clases sobre la dispersión dentro de cada clase; aplicando el análisis de forma independiente para masas y calcificaciones. *(≈95)* | Comparar la separabilidad benigno/maligno de las cinco representaciones mediante métricas de kernel (*kernel-target alignment* y *geometric difference* frente a kernels clásicos de referencia) y métricas geométricas (índice de Davies-Bouldin y razón de Fisher), por separado para masas y calcificaciones. *(≈40)* |
| **OE-4** | Entrenar un mismo clasificador MLP sobre cada uno de los cinco vectores de representación generados en el objetivo específico 2, manteniendo idéntica arquitectura, hiperparámetros y protocolo de entrenamiento en todas las condiciones. *(≈35)* | Entrenar un mismo clasificador MLP sobre cada una de las cinco representaciones, con idéntica arquitectura, hiperparámetros y protocolo de entrenamiento. *(≈20)* |
| **OE-5** | Evaluar si las diferencias de separabilidad observadas en el objetivo específico 3 se reflejan en la capacidad de clasificación binaria, comparando las métricas AUC-ROC, F1-Score, Accuracy, Precision y Recall obtenidas por el MLP en las cinco condiciones y analizando la correlación entre el ordenamiento de separabilidad y el de clasificación, con todos los resultados reportados por separado para masas y calcificaciones del CBIS-DDSM. | **Sin cambios** (Yaljá lo dio por válido). |
| **OE-6** | Analizar los beneficios y las limitaciones prácticas, incluidas las restricciones computacionales del simulador cuántico y el número de mediciones que requeriría un procesador real, para valorar la viabilidad de aplicar estas técnicas en un contexto de salud. | **Sin cambios** (Yaljá lo dio por válido). |

## Qué sale de cada objetivo y dónde queda

| Elemento que se quita | Dónde queda |
|---|---|
| OG: las cuatro métricas | OE-3 |
| OG: «sin transformación, PCA lineal y Kernel PCA con kernel RBF» | OE-2 |
| OG: «seleccionadas y escaladas», «integrando… en un mismo clasificador MLP» | OE-1 y OE-4 |
| OE-1: lectura DICOM, recorte a resolución original, PyRadiomics, SelectKBest, [0, π] | §5.3–5.6. El OE-1 conserva «DICOM», «máscara», «radiómicas», «seleccionadas y escaladas a ángulos» y la separación masas/calcificaciones |
| OE-2: «como referencia sin procesar / lineal / no lineal», «Qiskit Aer», «como entrada al clasificador MLP» | §5.1 y el cuadro de las cinco condiciones (§5.7). «Simuladas en Qiskit» se queda |
| OE-3: la explicación de cada métrica («como indicador de…», «como cociente de…») | §3.4, donde ya están definidas |
| OE-4: «generados en el objetivo específico 2» | Implícito por el orden |

## Lo que hay que cambiar después, si se aprueba

- **Reporte:** §1.4 y el comentario de cabecera del archivo; la pregunta de investigación en §1.2 («con capa de parámetros fijos», nota B1); la entrada D-041 de la bitácora (los objetivos dejan de ser «cambio mínimo» y los directores lo pidieron).
- **Archivos que citan los objetivos**, para revisar que el texto siga cuadrando: `0_Preliminares/resumen.tex`, `1.2_planteamiento.tex`, `3.2.7_parameter_shift.tex`, `3.4.8_spearman.tex`, `5.2_requerimientos.tex` (columna OE de la tabla de requerimientos), `5.10_M8_evaluacion.tex`, `6.2`, `6.6`, `6.7`, `6.8`, `7.0`, `7.2_objetivos.tex` y `7.4_viabilidad.tex`.
- **Deck:** la nueva diapositiva de objetivos (después de la pregunta) y «Los seis objetivos se cumplieron», con el mismo texto corto.
- **Artículo:** no enumera objetivos; solo hay que cambiar la pregunta y el uso de «variacional».
