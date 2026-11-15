# Reporte W2 · X15 — Escala $c^*$ del kernel cuántico calibrada con una regla no supervisada

## 1. Qué se hizo

Se implementó y ejecutó de principio a fin el notebook `Code/experiments/X15_Calibrated_Scale.ipynb` con el kernel `qml_cancer` (`jupyter nbconvert --to notebook --execute --inplace`), reutilizando literalmente las funciones de `Code/5a_Embeddings.ipynb`, `Code/5b_Quantum_Kernels.ipynb`, `Code/6_Separability.ipynb` y `Code/7_Classification.ipynb`:

1. **Reproducción a $c = 1$ (M5 y M6):** Se verificó que `FidelityStatevectorKernel(feature_map=fm).evaluate(1.0 * X)` sobre la submuestra de 200 lesiones de entrenamiento reproduce `K_Q_C4_c1.0` y `K_Q_C5_c1.0` de `Data/processed/m5/kernels_{ft}.npz` con diferencia máxima `0.000e+00` (`< 1e-10`), y que las métricas de separabilidad de kernel a $c = 1$ reproducen `6_alineamiento_kernel.csv`, `6_dimension_efectiva.csv` y `6_diferencia_geometrica_resumen.csv`.
2. **Calibración no supervisada de $c^*$:** Para cada subconjunto (`mass`, `calcification`) y mapa (`C4`, `C5`), se evaluó la mediana fuera de la diagonal de $K_Q(c\cdot X)$ en una malla de 30 valores log-espaciados en $[0.005, 1]$ y se aplicó bisección en $\log c$ desde el intervalo raíz más cercano a $c = 1$ hasta cumplir $|\text{mediana}_Q(c^*) - \text{mediana}_{\text{RBF}}| < 10^{-4}$.
3. **Métricas de kernel e interacción $x_i x_j$ en $c^*$:** Se calcularon la KTA centrada, su exceso sobre la media de 1,000 permutaciones y valor $p$, la dimensión efectiva $d_{\text{eff}}$, la diferencia geométrica regularizada $g_{\min}$ (mallas `paper` y `extended`) y la correlación de Pearson fuera de la diagonal entre $K_{\text{C4}}(c\cdot X)$ y el circuito sin término de producto `no_product` a $c^*$ y a $c = 1$.
4. **Embeddings exactos $\langle Z_i\rangle$ en $c^*$ (solo `train`):** Se calcularon los $\langle Z_i\rangle$ exactos con `Statevector` (`feature_map(c* * x)` seguido del ansatz `real_amplitudes(12, reps=1)` con $\theta$ de semilla 42) exclusivamente para las lesiones de entrenamiento (`1,318` en `mass`, `1,546` en `calcification`) y sus métricas de separabilidad sobre la submuestra de 200 lesiones (Davies-Bouldin, razón de Fisher $J$ y KTA lineal con 1,000 permutaciones).
5. **Validación cruzada 5-fold del MLP (solo `train`):** Se ejecutó el protocolo exacto del M7 (5 folds congelados de M4, semilla 42, sin evaluar el conjunto de prueba) para `C1`, `C4` ($c = 1$), `C5` ($c = 1$), `C4s` ($c^*$) y `C5s` ($c^*$).

## 2. Archivos producidos

- `Code/experiments/X15_Calibrated_Scale.ipynb`
- `Code/results/X15_c_calibrada.csv`
- `Code/results/X15_kernel_metricas.csv`
- `Code/results/X15_embedding_metricas.csv`
- `Code/results/X15_cv_resumen.csv`
- `Code/results/X15_cv_por_fold.csv`
- `Code/results/X15_verificaciones.csv`
- `Docs/Figures/X15_mediana_vs_c.png` (200 dpi)
- `Data/processed/x15/emb_c_star_mass.parquet` (`1,318` filas $\times$ `28` columnas)
- `Data/processed/x15/emb_c_star_calcification.parquet` (`1,546` filas $\times$ `28` columnas)
- `Other/verificacion/noche_1113/salidas/REPORTE_W2.md`
- `Other/verificacion/noche_1113/salidas/DONE_W2`

Confirmación de `git status --short`: entre los archivos modificados/nuevos del repositorio no se tocó ningún archivo existente; las únicas rutas escritas por esta tarea son las listadas arriba (en el árbol de trabajo coexisten modificaciones previas de otras tareas en curso).

## 3. Tabla de criterios de aceptación (`X15_verificaciones.csv`: 47/47 pasados)

| Criterio | Verificación | Valor observado | Umbral | Estado |
|---|---|---:|---:|---|
| **A1** | `max \|K_Q(1·X) − K_Q_C4_c1.0\|` (`mass` / `calcification`) | `0.000000e+00` / `0.000000e+00` | `< 1e-10` | **PASÓ** |
| **A1** | `max \|K_Q(1·X) − K_Q_C5_c1.0\|` (`mass` / `calcification`) | `0.000000e+00` / `0.000000e+00` | `< 1e-10` | **PASÓ** |
| **A2** | Error máx. KTA centrada, exceso y $p$ a $c = 1$ vs `6_alineamiento_kernel.csv` (`mass` C4, C5 / `calc` C4, C5) | `9.80e-17`, `9.71e-17` / `9.91e-17`, `9.71e-17` | `< 1e-9` | **PASÓ** |
| **A2** | Error máx. $d_{\text{eff}}$ a $c = 1$ vs `6_dimension_efectiva.csv` (`mass` C4, C5 / `calc` C4, C5) | `0.00e+00`, `0.00e+00` / `0.00e+00`, `0.00e+00` | `< 1e-6` | **PASÓ** |
| **A2** | Error máx. $g_{\min}$ a $c = 1$ vs `6_diferencia_geometrica_resumen.csv` (`mass` C4, C5 / `calc` C4, C5) | `0.00e+00`, `2.22e-16` / `0.00e+00`, `0.00e+00` | `< 1e-6` | **PASÓ** |
| **A3** | Error máx. AUC media CV de `C1`, `C4`, `C5` a $c = 1$ vs `7_cv_resumen.csv` (`analysis == 'main'`) | `0.000000e+00` (en las 6 combinaciones) | `< 1e-6` | **PASÓ** |
| **A3** | Error máx. AUC por fold de `C1`, `C4`, `C5` a $c = 1$ vs `7_cv_por_fold.csv` | `0.000000e+00` (en los 30 folds) | `< 1e-12` | **PASÓ** |
| **A4** | `\|mediana_Q(c*) − mediana_RBF\|` (`mass` C4 / `mass` C5) | `1.563916e-05` / `2.929406e-05` | `< 1e-4` | **PASÓ** |
| **A4** | `\|mediana_Q(c*) − mediana_RBF\|` (`calcification` C4 / `calcification` C5) | `1.898736e-05` / `1.379795e-05` | `< 1e-4` | **PASÓ** |
| **A5** | `case_id` de `test` presentes en `Data/processed/x15/emb_c_star_{mass,calcification}.parquet` | `0` (`0` global en `Data/processed/x15/`) | `== 0` | **PASÓ** |

## 4. Resultados principales (de los CSV generados)

- **Escala calibrada (`X15_c_calibrada.csv`):**
  - `mass` ($\text{mediana}_{\text{RBF}} = 0.601604$): `C4` $c^* = 0.018086$ ($\text{mediana}_Q = 0.601589$, 9 iteraciones, `monotone = True`); `C5` $c^* = 0.017646$ ($\text{mediana}_Q = 0.601575$, 8 iteraciones, `monotone = False`).
  - `calcification` ($\text{mediana}_{\text{RBF}} = 0.623886$): `C4` $c^* = 0.018736$ ($\text{mediana}_Q = 0.623867$, 8 iteraciones, `monotone = True`); `C5` $c^* = 0.018385$ ($\text{mediana}_Q = 0.623873$, 9 iteraciones, `monotone = False`).
- **Métricas de kernel en $c^*$ y correlación sin producto (`X15_kernel_metricas.csv`):**
  - En `mass`, el exceso de KTA centrada sube de `0.002999` (`C4`, $c=1$) y `0.005051` (`C5`, $c=1$) a `0.043811` (`C4`, $c^*$, $p = 0.000999$) y `0.044080` (`C5`, $c^*$, $p = 0.000999$), quedando por debajo del kernel RBF clásico (`0.049106`). La dimensión efectiva baja de `184.036933` y `171.317562` a `3.669077` y `3.614033` (frente a `2.819557` del RBF), y $g_{\min}$ pasa de `1.432798` y `1.511318` a `2.257214` y `2.253253` (ambos en `gaussian 1`, $\lambda = 0.001$; idénticos en la malla extendida y muy por debajo de $\sqrt{N} = \sqrt{200} \approx 14.14$).
  - En `calcification`, el exceso de KTA centrada sube de `0.006199` (`C4`, $c=1$) y `0.006579` (`C5`, $c=1$) a `0.145344` (`C4`, $c^*$, $p = 0.000999$) y `0.145963` (`C5`, $c^*$, $p = 0.000999$), también por debajo del RBF clásico (`0.151451`). La dimensión efectiva baja de `187.736876` y `167.593073` a `3.225509` y `3.194222` (frente a `2.566108` del RBF), y $g_{\min}$ pasa de `1.399921` y `1.700639` a `2.171256` y `2.166369` (`gaussian 1`, $\lambda = 0.001$; muy por debajo de $\sqrt{200} \approx 14.14$).
  - La correlación de Pearson fuera de la diagonal entre $K_{\text{C4}}(c\cdot X)$ y el mapa `no_product` (sin el término $x_i x_j$) sube de `0.700210` ($c = 1$) a `0.999976` ($c^*$) en `mass`, y de `0.690839` ($c = 1$) a `0.999990` ($c^*$) en `calcification`: a $c^* \approx 0.018$ se pierde la interacción cuadrática $x_i x_j$ (confirma H-031).
- **Métricas de embeddings $\langle Z_i\rangle$ en $c^*$ sobre la submuestra (`X15_embedding_metricas.csv`) y CV 5-fold del MLP (`X15_cv_resumen.csv`):**
  - En la submuestra de 200 lesiones, pasar de $c = 1$ a $c^*$ acerca las representaciones cuánticas a `C1`/`C2`: en `mass`, Davies-Bouldin baja de `5.898499` (`C4`) y `13.345693` (`C5`) a `3.579657` (`C4s`) y `3.737368` (`C5s`) (`C1` `4.301005`), Fisher $J$ pasa de `0.449410` y `0.667788` a `0.667358` y `0.702858` (`C1` `0.669206`), y la KTA lineal sube de `0.040873` y `0.011858` a `0.080530` y `0.080481` (`C1` `0.070173`). En `calcification`, Davies-Bouldin baja de `6.889878` y `6.246501` a `2.513690` y `2.418556` (`C1` `2.387395`), Fisher $J$ sube de `0.398577` y `0.753183` a `1.293437` y `1.492428` (`C1` `1.283713`), y la KTA lineal sube de `0.030658` y `0.040915` a `0.141636` y `0.151937` (`C1` `0.181249`).
  - En la validación cruzada de 5 folds del MLP sobre `train`, el AUC medio sube en `mass` de `0.564722 ± 0.078598` (`C4`) y `0.563481 ± 0.024219` (`C5`) a `0.632532 ± 0.050328` (`C4s`) y `0.644475 ± 0.061102` (`C5s`), sin superar a `C1` (`0.652174 ± 0.067734`). En `calcification`, sube de `0.639859 ± 0.041158` (`C4`) y `0.666648 ± 0.034741` (`C5`) a `0.739775 ± 0.045389` (`C4s`) y `0.746942 ± 0.030041` (`C5s`), igualando dentro de una desviación estándar entre folds a `C1` (`0.742035 ± 0.038141`).
  - **Conclusión global:** Calibrar $c^*$ con la regla no supervisada de la mediana no cambia la conclusión del M6 ni del M7 y elimina la interacción $x_i x_j$.

## 5. Decisiones tomadas, dudas y limitaciones

- **No monotonía local de `C5` a gran escala:** En la malla de 30 puntos en $[0.005, 1]$, `C4` es estrictamente decreciente (`monotone = True`), mientras que `C5` presenta una ligera subida local en $c \in [0.2395, 0.5736]$ (de $\sim 0.003$ a $\sim 0.009\text{--}0.011$, ya visible entre $c = 0.2$ y $c = 0.5$ en `5b_concentracion_kernel.csv`) antes de caer a $\sim 3\times 10^{-5}$ en $c = 1$. Para $c \le 0.2$ es estrictamente monótona y solo cruza la mediana del RBF una vez; conforme a la regla fijada, se reportó `monotone = False` para `C5` y se tomó el intervalo raíz más cercano a $c = 1$.
- **Nomenclatura en `X15_cv_resumen.csv` y `X15_cv_por_fold.csv`:** Se conservaron exactamente las 18 y 13 columnas de `7_cv_resumen.csv` y `7_cv_por_fold.csv`, identificando los embeddings en $c^*$ como `C4s` y `C5s` (en correspondencia directa con las columnas `C4s_01..C4s_12` y `C5s_01..C5s_12` de `emb_c_star_{ft}.parquet`).
- **Limitaciones:** La calibración de $c^*$ se realiza sobre la submuestra estratificada de 200 lesiones de entrenamiento (D-028) y la evaluación del MLP se restringe a la validación cruzada 5-fold en entrenamiento para preservar intacto el conjunto de prueba oficial.

---

## Continuación W2b — Intervalos de las diferencias frente a `C1` y a $c = 1$ con $c^*$

### 1. Qué se añadió

Se añadieron al final de `Code/experiments/X15_Calibrated_Scale.ipynb` (sin modificar ninguna de las 19 celdas previas) las celdas correspondientes a la continuación W2b y se re-ejecutó el notebook completo:

1. **Bootstrap estratificado de diferencias de métricas de embeddings (`Code/results/X15_bootstrap_embedding.csv`):** $B = 2,000$ remuestreos estratificados por clase con `np.random.default_rng(42)` sobre la submuestra de 200 lesiones (mismo esquema que W1/X14) para `davies_bouldin`, `fisher_j` y `kta_linear`, evaluando `C4s - C1`, `C5s - C1`, `C4s - C4` y `C5s - C5` en las variantes `raw` y `standardized` (media y desviación estándar por coordenada ajustadas sobre todo el `train` del subconjunto sin reajustar en cada remuestreo).
2. **Diferencias de AUC pareadas por fold en validación cruzada (`Code/results/X15_cv_diferencias.csv`):** Para `C4s - C1`, `C5s - C1`, `C4s - C4` y `C5s - C5` sobre los 5 folds congelados de M4, se calcularon la media, desviación estándar (`ddof=1`), mínimo, máximo y número de folds con diferencia positiva (`positive_folds` de `5`).
3. **Verificaciones adicionales (`Code/results/X15_verificaciones.csv`, 53/53 pasadas):** Se comprobó que la estimación puntual del bootstrap con índices identidad reproduce `X15_embedding_metricas.csv` (`0.000e+00`, `< 1e-12`), que Fisher $J$ es invariante ante la estandarización por coordenada (`< 1e-8`), que cada intervalo contiene `boot_mean` con `B = 2000`, que las medias de `X15_cv_diferencias.csv` coinciden con las diferencias de `auc_mean` de `X15_cv_resumen.csv` (`< 1e-12`) y que los 5 CSV previos de W2 (`X15_c_calibrada.csv`, `X15_kernel_metricas.csv`, `X15_embedding_metricas.csv`, `X15_cv_resumen.csv`, `X15_cv_por_fold.csv`) no cambiaron bit a bit (`0` diferencias de bytes frente a la copia previa a la re-ejecución).

### 2. Resumen de `X15_bootstrap_embedding.csv` ($B = 2,000$)

| `finding_type` | `variant` | `metric` | `comparison` | `point` | `boot_mean` | `ci_low` | `ci_high` | `share_above_0` |
|---|---|---|---|---:|---:|---:|---:|---:|
| `mass` | `raw` | `davies_bouldin` | `C4s - C1` | `-0.721347` | `-0.737547` | `-1.804054` | `0.003639` | `0.0255` |
| `mass` | `raw` | `davies_bouldin` | `C5s - C1` | `-0.563637` | `-0.599276` | `-1.645316` | `0.139614` | `0.0450` |
| `mass` | `raw` | `davies_bouldin` | `C4s - C4` | `-2.318842` | `-1.972462` | `-4.994471` | `0.499597` | `0.0475` |
| `mass` | `raw` | `davies_bouldin` | `C5s - C5` | `-9.608325` | `-6.360809` | `-12.447067` | `-1.879650` | `0.0040` |
| `mass` | `raw` | `fisher_j` | `C4s - C1` | `-0.001848` | `-0.010782` | `-0.550388` | `0.532173` | `0.4775` |
| `mass` | `raw` | `fisher_j` | `C5s - C1` | `0.033652` | `0.017112` | `-0.502400` | `0.563197` | `0.5260` |
| `mass` | `raw` | `fisher_j` | `C4s - C4` | `0.217948` | `0.268457` | `-0.261791` | `0.888849` | `0.8270` |
| `mass` | `raw` | `fisher_j` | `C5s - C5` | `0.035071` | `0.049602` | `-0.603256` | `0.725657` | `0.5600` |
| `mass` | `raw` | `kta_linear` | `C4s - C1` | `0.010357` | `0.009537` | `-0.013082` | `0.032229` | `0.8120` |
| `mass` | `raw` | `kta_linear` | `C5s - C1` | `0.010307` | `0.009756` | `-0.012106` | `0.031605` | `0.8300` |
| `mass` | `raw` | `kta_linear` | `C4s - C4` | `0.039657` | `0.037582` | `-0.016709` | `0.105543` | `0.8805` |
| `mass` | `raw` | `kta_linear` | `C5s - C5` | `0.068622` | `0.062240` | `0.001032` | `0.137508` | `0.9765` |
| `mass` | `standardized` | `davies_bouldin` | `C4s - C1` | `0.221636` | `0.050325` | `-1.248259` | `0.780833` | `0.6540` |
| `mass` | `standardized` | `davies_bouldin` | `C5s - C1` | `0.342224` | `0.147733` | `-1.181093` | `0.807038` | `0.7510` |
| `mass` | `standardized` | `davies_bouldin` | `C4s - C4` | `-2.298183` | `-1.730409` | `-4.012206` | `0.395274` | `0.0495` |
| `mass` | `standardized` | `davies_bouldin` | `C5s - C5` | `-3.921026` | `-2.801484` | `-5.620040` | `-0.246790` | `0.0180` |
| `mass` | `standardized` | `fisher_j` | `C4s - C1` | `-0.001848` | `-0.010782` | `-0.550388` | `0.532173` | `0.4775` |
| `mass` | `standardized` | `fisher_j` | `C5s - C1` | `0.033652` | `0.017112` | `-0.502400` | `0.563197` | `0.5260` |
| `mass` | `standardized` | `fisher_j` | `C4s - C4` | `0.217948` | `0.268457` | `-0.261791` | `0.888849` | `0.8270` |
| `mass` | `standardized` | `fisher_j` | `C5s - C5` | `0.035071` | `0.049602` | `-0.603256` | `0.725657` | `0.5600` |
| `mass` | `standardized` | `kta_linear` | `C4s - C1` | `0.007806` | `0.009277` | `-0.014207` | `0.034433` | `0.8045` |
| `mass` | `standardized` | `kta_linear` | `C5s - C1` | `0.007057` | `0.008749` | `-0.013058` | `0.032759` | `0.8000` |
| `mass` | `standardized` | `kta_linear` | `C4s - C4` | `0.031645` | `0.028684` | `-0.018363` | `0.087050` | `0.8680` |
| `mass` | `standardized` | `kta_linear` | `C5s - C5` | `0.039589` | `0.033156` | `-0.017650` | `0.092528` | `0.8885` |
| `calcification` | `raw` | `davies_bouldin` | `C4s - C1` | `0.126295` | `0.171131` | `-0.525138` | `1.116502` | `0.6490` |
| `calcification` | `raw` | `davies_bouldin` | `C5s - C1` | `0.031161` | `0.068881` | `-0.561797` | `0.852521` | `0.5565` |
| `calcification` | `raw` | `davies_bouldin` | `C4s - C4` | `-4.376188` | `-3.966914` | `-9.113808` | `-1.298096` | `0.0010` |
| `calcification` | `raw` | `davies_bouldin` | `C5s - C5` | `-3.827946` | `-3.489699` | `-6.436269` | `-1.300885` | `0.0005` |
| `calcification` | `raw` | `fisher_j` | `C4s - C1` | `0.009724` | `0.016148` | `-0.619525` | `0.728250` | `0.5165` |
| `calcification` | `raw` | `fisher_j` | `C5s - C1` | `0.208714` | `0.214984` | `-0.335299` | `0.830405` | `0.7575` |
| `calcification` | `raw` | `fisher_j` | `C4s - C4` | `0.894860` | `0.964418` | `0.237607` | `1.856263` | `0.9945` |
| `calcification` | `raw` | `fisher_j` | `C5s - C5` | `0.739245` | `0.783053` | `-0.079020` | `1.748488` | `0.9620` |
| `calcification` | `raw` | `kta_linear` | `C4s - C1` | `-0.039613` | `-0.039809` | `-0.112526` | `0.035607` | `0.1365` |
| `calcification` | `raw` | `kta_linear` | `C5s - C1` | `-0.029312` | `-0.029652` | `-0.097581` | `0.040268` | `0.1890` |
| `calcification` | `raw` | `kta_linear` | `C4s - C4` | `0.110978` | `0.106569` | `0.024408` | `0.204488` | `0.9955` |
| `calcification` | `raw` | `kta_linear` | `C5s - C5` | `0.111022` | `0.107090` | `0.013316` | `0.210774` | `0.9900` |
| `calcification` | `standardized` | `davies_bouldin` | `C4s - C1` | `1.187892` | `1.146326` | `0.492035` | `2.079107` | `0.9995` |
| `calcification` | `standardized` | `davies_bouldin` | `C5s - C1` | `0.816910` | `0.775853` | `0.287268` | `1.322932` | `0.9975` |
| `calcification` | `standardized` | `davies_bouldin` | `C4s - C4` | `-6.604947` | `-4.673902` | `-8.713192` | `-2.100262` | `0.0000` |
| `calcification` | `standardized` | `davies_bouldin` | `C5s - C5` | `-5.339300` | `-4.233883` | `-7.035958` | `-2.011998` | `0.0000` |
| `calcification` | `standardized` | `fisher_j` | `C4s - C1` | `0.009724` | `0.016148` | `-0.619525` | `0.728250` | `0.5165` |
| `calcification` | `standardized` | `fisher_j` | `C5s - C1` | `0.208714` | `0.214984` | `-0.335299` | `0.830405` | `0.7575` |
| `calcification` | `standardized` | `fisher_j` | `C4s - C4` | `0.894860` | `0.964418` | `0.237607` | `1.856263` | `0.9945` |
| `calcification` | `standardized` | `fisher_j` | `C5s - C5` | `0.739245` | `0.783053` | `-0.079020` | `1.748488` | `0.9620` |
| `calcification` | `standardized` | `kta_linear` | `C4s - C1` | `-0.058458` | `-0.055749` | `-0.115649` | `0.003726` | `0.0340` |
| `calcification` | `standardized` | `kta_linear` | `C5s - C1` | `-0.026840` | `-0.024525` | `-0.072404` | `0.025306` | `0.1635` |
| `calcification` | `standardized` | `kta_linear` | `C4s - C4` | `0.099038` | `0.091872` | `0.029025` | `0.166704` | `0.9990` |
| `calcification` | `standardized` | `kta_linear` | `C5s - C5` | `0.121144` | `0.115660` | `0.041496` | `0.201249` | `1.0000` |

### 3. Resumen de `X15_cv_diferencias.csv` (diferencias de AUC pareadas en 5 folds)

| `finding_type` | `comparison` | `mean` | `std` | `min` | `max` | `positive_folds` | `n_folds` |
|---|---|---:|---:|---:|---:|---:|---:|
| `mass` | `C4s - C1` | `-0.019642` | `0.032716` | `-0.060782` | `0.027559` | `1` | `5` |
| `mass` | `C5s - C1` | `-0.007699` | `0.029707` | `-0.053912` | `0.026651` | `3` | `5` |
| `mass` | `C4s - C4` | `0.067809` | `0.042458` | `0.022505` | `0.123622` | `5` | `5` |
| `mass` | `C5s - C5` | `0.080994` | `0.071718` | `0.032041` | `0.205307` | `5` | `5` |
| `calcification` | `C4s - C1` | `-0.002260` | `0.010955` | `-0.015179` | `0.014166` | `1` | `5` |
| `calcification` | `C5s - C1` | `0.004907` | `0.019003` | `-0.019274` | `0.032976` | `3` | `5` |
| `calcification` | `C4s - C4` | `0.099916` | `0.052668` | `0.037560` | `0.161156` | `5` | `5` |
| `calcification` | `C5s - C5` | `0.080295` | `0.045988` | `0.023095` | `0.140754` | `5` | `5` |

### 4. Lectura de W2b

- **Frente a `C1` (`C4s - C1`, `C5s - C1`):** Ninguna de las diferencias puntuales aparentes a favor de `C4s` o `C5s` sobre la submuestra excluye al cero en su intervalo bootstrap al 95 % (`DB` `raw` en `mass`: `[-1.804054, +0.003639]` y `[-1.645316, +0.139614]`; `Fisher J` en `calcification` para `C5s - C1`: `[-0.335299, +0.830405]`; `kta_linear` en `mass`: `[-0.013082, +0.032229]` y `[-0.012106, +0.031605]`). Además, al estandarizar las coordenadas con la media y desviación de `train` (`standardized`), la ventaja puntual en `DB` de `mass` se invierte (`+0.221636` y `+0.342224`) y en `calcification` `C1` supera con IC 95 % que excluye al cero tanto a `C4s` (`[+0.492035, +2.079107]`) como a `C5s` (`[+0.287268, +1.322932]`).
- **En validación cruzada de 5 folds (`X15_cv_diferencias.csv`):** Las mejoras respecto a $c = 1$ (`C4s - C4` y `C5s - C5`) son positivas en **5 de 5 folds** en ambos subconjuntos (`+0.067809` y `+0.080994` en `mass`; `+0.099916` y `+0.080295` en `calcification`), mientras que frente a `C1` las diferencias oscilan alrededor de cero (`1/5` folds positivos para `C4s - C1` y `3/5` para `C5s - C1` en ambos subconjuntos; en `calcification` `C5s - C1` tiene media `+0.004907 ± 0.019003` con rango `[-0.019274, +0.032976]`).
