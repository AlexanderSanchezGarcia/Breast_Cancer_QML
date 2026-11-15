# Reporte W4 · Inventario del uso del conjunto de prueba y corrección de Holm

**Quién lo hizo.** El worker Gemini W4 escribió `Code/tools/inventario_test.py` y `Code/results/uso_test_holm.csv`, y se quedó sin cuota antes de redactar este reporte. Lo completó el coordinador el 13 nov:
- volvió a ejecutar el script, y la salida es idéntica byte a byte;
- comprobó el caso de prueba de Holm: [0.01, 0.04, 0.03, 0.005] → [0.03, 0.06, 0.06, 0.02];
- localizó por script la celda de cada notebook que escribe un CSV de prueba.

## 1. Inventario: cada uso del conjunto de prueba

| Experimento | Notebook y celda que escribe el resultado | Qué se evaluó en prueba | Comparaciones en el CSV de diferencias | Decisión que lo motivó | Dónde se reporta |
|---|---|---|---|---|---|
| M7 principal | `7_Classification.ipynb`, celda 28 → `7_test.csv`, `7_test_diferencias.csv` (filas `main`) | MLP sobre C1–C5, una vez por modelo | 14 (C2–C5 frente a C1, C4/C5 frente a C3, C5 frente a C4; dos subconjuntos) | D-018, D-036: diseño fijado antes de ver la prueba | §6.3, Tabla de clasificación |
| M7 sensibilidad | misma celda (filas `sensitivity`) | C4/C5 con reps = 2 y con k = 8 (embeddings de X3) | 30 | D-037: se evaluó después de conocer el resultado principal | §6.3 |
| X4 | `X4_QSVM_and_67_Features.ipynb`, celda 29 → `X4_test*.csv` | QSVM sobre los kernels de C4/C5, SVM clásico y las codificaciones de 67 features | 22 | D-038, posterior al M7 | §6.4 |
| X6 | `X6_Searching_for_Advantage.ipynb`, celda 14 → `X6_test.csv` | Los dos contendientes globales, «Clásico (todos)» y «Cuántico (todos)» | 2 | D-038, posterior al M7 | §6.4 |
| X8 | `X8_Trained_Theta.ipynb`, celda 19 → `X8_test*.csv` | MLP con θ entrenado (C4, C5) | 8 | H-054, posterior al M7 | §6.3, Tabla de θ entrenado |
| X10 | `X10_Tree_Classifiers.ipynb`, celda 40 → `X10_test*.csv` | Árboles, *random forest* y XGBoost sobre C1–C5, y el MLP con 3 folds | 122 | D-043, posterior al M7 | §6.3 |
| X12 | `X12_Richer_Readouts.ipynb`, celda 23 → `X12_test*.csv` | Tres lecturas más ricas del estado con el MLP | 24 | D-045, posterior a la entrega del 3 nov | anexo de la defensa (no está en el reporte) |

No usan el conjunto de prueba: M6, X1, X2, X3 (salvo los embeddings que reutiliza la sensibilidad del M7), X5, X7, X9, X11, X13, X14 y X15. El M8 solo lee las predicciones guardadas por el M7, sin evaluar modelos nuevos.

Resultado: cada **modelo** se evaluó una sola vez en la prueba, como pide D-018. Pero la **prueba como conjunto** se usó en siete análisis: la familia de comparaciones crece de 14 a 222, y la mayoría de esos análisis se diseñaron después de conocer el resultado del M7.

## 2. Corrección de Holm (α = 0.05)

El valor p bilateral bootstrap es p = min(1, 2·min(s, 1 − s)), donde s es la columna `share_above_0`, con un piso de 1/B y B = 2,000.

| Familia | Pruebas | Significativas sin corregir | Con Holm | Pierden la significancia |
|---|---|---|---|---|
| F1 · M7 principal | 14 | 7 | 5 | 2 |
| F1, solo frente a C1 | 8 | 4 | 3 | 1 |
| F2 · F1 + sensibilidad del M7 | 44 | 22 | 8 | 14 |
| F3 · todas | 222 | 81 | 0 | 81 |

**F3 no es interpretable con este bootstrap.** Con B = 2,000 el menor valor p posible es 1/2,000 = 0.0005, y Holm lo multiplica por el número de pruebas: 0.0005 × 222 = 0.11 > 0.05. Ninguna diferencia podía sobrevivir, por grande que fuera. Para corregir sobre todas las comparaciones haría falta un bootstrap mucho más largo (B ≳ 10,000 por prueba), y eso significa volver a usar la prueba. **No se recomienda.**

**Qué cambia en F1 (las 14 comparaciones del M7):**
- **Masas.** C4 − C1 = −0.122 sigue siendo significativa (p de Holm 0.033). En cambio, **C5 − C1 = −0.070 deja de serlo** (p de 0.044 a 0.352), y también **C4 − C3 = −0.116** (p de 0.006 a 0.054).
- **Calcificaciones.** Las cuatro diferencias cuántico − clásico significativas sobreviven: C4 − C1, C4 − C3, C5 − C1 y C5 − C3, con p de Holm entre 0.007 y 0.040.

**Qué cambia en F2 (F1 más la sensibilidad):**
- **Masas.** Ninguna diferencia sobrevive; C4 − C1 pasa a p = 0.108.
- **Calcificaciones.** Sobreviven C4 − C1, C4 − C3 y C5 − C1 del diseño principal, las cuatro de k = 8 y C5 (reps = 2) − C1.

**Ninguna diferencia a favor de lo cuántico es significativa en ninguna familia, con o sin corrección.** La conclusión «ningún modelo cuántico va significativamente delante» no cambia.

## 3. Frases del reporte que dependen de una diferencia que deja de ser significativa

Hay que revisarlas en §6.3, §6.8 y §7. Conviene buscar las frases que dicen que el MLP clasifica **significativamente** peor sobre C4/C5 en masas:
- con la corrección de la familia principal, eso solo se sostiene para C4;
- con la familia que incluye la sensibilidad, para ninguna de las dos.

La frase general «de 0.07 a 0.14 menos de AUC» es descriptiva y puede quedarse si no se le atribuye significancia a cada diferencia.

## 4. Propuesta para el autor (decisión pendiente)

1. Declarar en §6.0 la tabla de la sección 1, es decir, todas las veces que se usó la prueba.
2. Adoptar F1 como familia confirmatoria, con Holm, y presentar los análisis posteriores (sensibilidad del M7, X4, X6, X8, X10 y X12) como exploratorios, sin valor p confirmatorio. Es la opción que permite el diseño, porque la otra opción del director, reportar la sensibilidad solo en validación cruzada, implicaría quitar del reporte cifras de prueba ya publicadas en la entrega del 3 nov.
3. Alternativa: reportar la sensibilidad del M7 solo con validación cruzada y dejar sus cifras de prueba en un anexo.
