# Reporte W1 · X14 — Separabilidad: embeddings estandarizados e intervalos bootstrap de las diferencias

## 1. Archivos producidos
- `Code/experiments/X14_Separability_Inference.ipynb` (notebook ejecutado de principio a fin con `jupyter nbconvert --to notebook --execute --inplace`).
- `Code/results/X14_metricas_estandarizadas.csv` (40 filas: 2 subconjuntos × 2 muestras [`subsample`, `full train`] × 2 variantes [`raw`, `standardized`] × 5 condiciones `C1`–`C5`).
- `Code/results/X14_bootstrap_embedding.csv` (84 filas: 2 subconjuntos × 2 variantes × 3 métricas × 7 comparaciones pareadas, $B = 2000$).
- `Code/results/X14_bootstrap_kernel.csv` (30 filas: 2 subconjuntos × [`kta_centered` y `effective_dimension` en `RBF`, `C4`, `C5`, `C4 - RBF`, `C5 - RBF`, `C5 - C4` con $B = 2000$; `g_min` en malla `paper` para `C4`, `C5` y `C5 - C4` con $B_g = 200$]).
- `Code/results/X14_verificaciones.csv` (16 comprobaciones programáticas de los criterios A1–A6: 16/16 `True`).
- `Docs/Figures/X14_bootstrap_diferencias.png` (panel $2 \times 6$ a 200 dpi con intervalos bootstrap al 95 % de las diferencias $C_q - C_1$ en embeddings `raw` vs. `standardized` y comparaciones de la familia de kernels a $c = 1$).
- `Other/verificacion/noche_1113/salidas/REPORTE_W1.md` y `Other/verificacion/noche_1113/salidas/DONE_W1`.

---

## 2. Tabla de criterios de aceptación (`Code/results/X14_verificaciones.csv`)

| Check | Valor | Pasó |
| :--- | :---: | :---: |
| `A1: raw subsample davies_bouldin matches 6_metricas_embedding.csv (< 1e-9)` | `0.0` | `True` |
| `A1: raw subsample fisher_j matches 6_metricas_embedding.csv (< 1e-9)` | `5.551115123125783e-17` | `True` |
| `A1: raw subsample kta_linear matches 6_metricas_embedding.csv (< 1e-9)` | `9.71445146547012e-17` | `True` |
| `A2a: centered KTA (c = 1) matches 6_alineamiento_kernel.csv (< 1e-9)` | `6.938893903907228e-17` | `True` |
| `A2b: effective dimension (c = 1) matches 6_dimension_efectiva.csv (< 1e-6)` | `0.0` | `True` |
| `A2c: regularized g_min (paper grid, c = 1) matches 6_diferencia_geometrica_resumen.csv (< 1e-6)` | `2.220446049250313e-16` | `True` |
| `A3: raw permutation p_db equals 6_metricas_embedding.csv (exact)` | `0.0` | `True` |
| `A3: raw permutation p_fisher equals 6_metricas_embedding.csv (exact)` | `0.0` | `True` |
| `A3: raw permutation p_kta_linear equals 6_metricas_embedding.csv (exact)` | `0.0` | `True` |
| `A4a: Fisher J standardized equals Fisher J raw for every condition and sample (< 1e-8)` | `7.216449660063518e-15` | `True` |
| `A4b: Fisher J(C1 std) equals Fisher J(C2 std) in both subsets and samples (< 1e-8)` | `2.9976021664879227e-15` | `True` |
| `A5a: embedding bootstrap point estimates with identity indices reproduce step 1°/2° (< 1e-12)` | `4.440892098500626e-16` | `True` |
| `A5b: kernel bootstrap point estimates with identity indices reproduce step 1° (< 1e-12)` | `6.661338147750939e-16` | `True` |
| `A6a: every embedding bootstrap CI contains its boot_mean` | `-1.7974770977202682e-16` | `True` |
| `A6b: every kernel bootstrap CI contains its boot_mean` | `-0.003038777312359652` | `True` |
| `A6c: B is 2000 in all embedding/KTA/d_eff rows and 200 in all g_min rows` | `0.0` | `True` |

---

## 3. Resumen numérico

### 3.1 Estandarización por coordenada en la Familia B (`X14_metricas_estandarizadas.csv`)
Desviación estándar media por coordenada en `full train` (`split == 'train'`):
- **Masas ($n = 1318$):** `C1 = 0.9076`, `C2 = 0.5980`, `C3 = 0.1484`, `C4 = 0.0579`, `C5 = 0.1800`.
- **Calcificaciones ($n = 1546$):** `C1 = 0.9075`, `C2 = 0.6037`, `C3 = 0.1457`, `C4 = 0.0479`, `C5 = 0.1777`.

Comparación de métricas crudas (`raw`) frente a estandarizadas por coordenada (`standardized`):

| Subconjunto | Muestra | Cond. | DB (`raw`) | $p_{\text{DB}}$ (`raw`) | DB (`std`) | $p_{\text{DB}}$ (`std`) | Fisher $J$ (`raw` = `std`) | $p_{\text{Fisher}}$ | KTA lin. (`raw`) | $p_{\text{KTA}}$ (`raw`) | KTA lin. (`std`) | $p_{\text{KTA}}$ (`std`) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `mass` | `subsample` (200) | `C1` | `4.3010` | `0.0010` | `4.3011` | `0.0010` | `0.6692` | `0.0040` | `0.0702` | `0.0010` | `0.0702` | `0.0010` |
| `mass` | `subsample` (200) | `C2` | `4.3010` | `0.0010` | `8.2358` | `0.0020` | `0.6692` | `0.0040` | `0.0702` | `0.0010` | `0.0427` | `0.0020` |
| `mass` | `subsample` (200) | `C3` | `5.5641` | `0.0010` | `7.8212` | `0.0020` | `0.7807` | `0.0020` | `0.0588` | `0.0010` | `0.0516` | `0.0020` |
| `mass` | `subsample` (200) | `C4` | `5.8985` | `0.0020` | `6.8210` | `0.0020` | `0.4494` | `0.0500` | `0.0409` | `0.0010` | `0.0463` | `0.0020` |
| `mass` | `subsample` (200) | `C5` | `13.3457` | `0.4086` | `8.5644` | `0.0080` | `0.6678` | `0.0030` | `0.0119` | `0.4056` | `0.0376` | `0.0080` |
| `mass` | `full train` (1318) | `C1` | `4.6262` | `0.0010` | `4.6264` | `0.0010` | `0.4540` | `0.0010` | `0.0617` | `0.0010` | `0.0617` | `0.0010` |
| `mass` | `full train` (1318) | `C2` | `4.6262` | `0.0010` | `10.1082` | `0.0010` | `0.4540` | `0.0010` | `0.0617` | `0.0010` | `0.0294` | `0.0010` |
| `mass` | `full train` (1318) | `C3` | `5.7307` | `0.0010` | `10.6635` | `0.0010` | `0.4407` | `0.0010` | `0.0561` | `0.0010` | `0.0287` | `0.0010` |
| `mass` | `full train` (1318) | `C4` | `10.3235` | `0.0010` | `12.7253` | `0.0010` | `0.1283` | `0.0010` | `0.0152` | `0.0010` | `0.0156` | `0.0010` |
| `mass` | `full train` (1318) | `C5` | `16.8565` | `0.0010` | `12.7631` | `0.0010` | `0.2115` | `0.0010` | `0.0075` | `0.0010` | `0.0176` | `0.0010` |
| `calcification` | `subsample` (200) | `C1` | `2.3874` | `0.0010` | `2.3874` | `0.0010` | `1.2837` | `0.0010` | `0.1812` | `0.0010` | `0.1812` | `0.0010` |
| `calcification` | `subsample` (200) | `C2` | `2.3874` | `0.0010` | `6.0277` | `0.0010` | `1.2837` | `0.0010` | `0.1812` | `0.0010` | `0.0726` | `0.0010` |
| `calcification` | `subsample` (200) | `C3` | `2.9950` | `0.0010` | `6.3602` | `0.0010` | `1.3898` | `0.0010` | `0.1612` | `0.0010` | `0.0704` | `0.0010` |
| `calcification` | `subsample` (200) | `C4` | `6.8899` | `0.0180` | `10.1802` | `0.1299` | `0.3986` | `0.1518` | `0.0307` | `0.0100` | `0.0238` | `0.1129` |
| `calcification` | `subsample` (200) | `C5` | `6.2465` | `0.0050` | `8.5436` | `0.0250` | `0.7532` | `0.0030` | `0.0409` | `0.0050` | `0.0333` | `0.0250` |
| `calcification` | `full train` (1546) | `C1` | `2.5823` | `0.0010` | `2.5823` | `0.0010` | `1.0613` | `0.0010` | `0.1631` | `0.0010` | `0.1631` | `0.0010` |
| `calcification` | `full train` (1546) | `C2` | `2.5823` | `0.0010` | `6.8450` | `0.0010` | `1.0613` | `0.0010` | `0.1631` | `0.0010` | `0.0563` | `0.0010` |
| `calcification` | `full train` (1546) | `C3` | `3.1817` | `0.0010` | `7.4075` | `0.0010` | `1.0039` | `0.0010` | `0.1495` | `0.0010` | `0.0538` | `0.0010` |
| `calcification` | `full train` (1546) | `C4` | `5.2830` | `0.0010` | `7.6255` | `0.0010` | `0.4225` | `0.0010` | `0.0460` | `0.0010` | `0.0413` | `0.0010` |
| `calcification` | `full train` (1546) | `C5` | `11.2080` | `0.0010` | `11.4060` | `0.0010` | `0.3068` | `0.0010` | `0.0131` | `0.0010` | `0.0191` | `0.0010` |

- **Hallazgos clave sobre estandarización:**
  1. `fisher_j` es exactamente invariante (`|dif| = 7.22e-15 < 1e-8`) ante la estandarización por coordenada y cumple `Fisher J(C1 std) = Fisher J(C2 std)` (`|dif| = 3.00e-15 < 1e-8`).
  2. `C1` proviene de un escalado por cuantiles uniformes en $[0, \pi]$, por lo que sus 12 coordenadas tienen varianza prácticamente idéntica y su separabilidad casi no cambia al estandarizar. En cambio, `C2` (PCA) y `C3` (Kernel PCA) concentran varianza en las primeras componentes; estandarizar por coordenada amplifica las últimas componentes de baja varianza a varianza unitaria, deteriorando DB y KTA lineal y rompiendo la equivalencia ortogonal entre `C1` y `C2`.
  3. En masas (`subsample`), la estandarización mejora `C5` (DB baja de `13.3457` [$p = 0.4086$] a `8.5644` [$p = 0.0080$]; KTA lineal sube de `0.0119` [$p = 0.4056$] a `0.0376` [$p = 0.0080$]) y sube ligeramente la KTA lineal de `C4` (`0.0409` $\to$ `0.0463`), aunque empeora el DB de `C4` (`5.8985` $\to$ `6.8210`). En calcificaciones (`subsample`), la estandarización empeora tanto `C4` (DB `6.8899` [$p = 0.0180$] $\to$ `10.1802` [$p = 0.1299$]; KTA lineal `0.0307` [$p = 0.0100$] $\to$ `0.0238` [$p = 0.1129$]) como `C5` (DB `6.2465` $\to$ `8.5436`; KTA lineal `0.0409` $\to$ `0.0333`). En ambos subconjuntos y tamaños muestrales (`subsample` y `full train`), `C1` sigue superando a `C4` y `C5` en las tres métricas tras estandarizar.

### 3.2 Intervalos bootstrap en la Familia B (`X14_bootstrap_embedding.csv`, $B = 2000$)
Principales diferencias cuánticas frente a `C1` y entre `C5` y `C4` (estimación puntual, media bootstrap, IC 95 % percentil y `share_above_0`):

| Subconjunto | Variante | Métrica | Comparación | `point` | `boot_mean` | `ci_low` | `ci_high` | `share_above_0` |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `mass` | `raw` | `davies_bouldin` | `C4 - C1` | `+1.5975` | `+1.2349` | `-1.7438` | `+4.3846` | `0.8370` |
| `mass` | `raw` | `davies_bouldin` | `C5 - C1` | `+9.0447` | `+5.7615` | `+0.7852` | `+12.0555` | `0.9895` |
| `mass` | `raw` | `davies_bouldin` | `C5 - C4` | `+7.4472` | `+4.5266` | `-0.0135` | `+10.6595` | `0.9740` |
| `mass` | `standardized` | `davies_bouldin` | `C4 - C1` | `+2.5198` | `+1.7807` | `-1.2071` | `+4.3284` | `0.9225` |
| `mass` | `standardized` | `davies_bouldin` | `C5 - C1` | `+4.2632` | `+2.9492` | `-0.4878` | `+5.9498` | `0.9650` |
| `mass` | `standardized` | `davies_bouldin` | `C5 - C4` | `+1.7434` | `+1.1685` | `-1.2601` | `+3.7582` | `0.8460` |
| `mass` | `raw` = `std` | `fisher_j` | `C4 - C1` | `-0.2198` | `-0.2792` | `-0.9150` | `+0.3293` | `0.1775` |
| `mass` | `raw` = `std` | `fisher_j` | `C5 - C1` | `-0.0014` | `-0.0325` | `-0.7171` | `+0.6683` | `0.4675` |
| `mass` | `raw` = `std` | `fisher_j` | `C5 - C4` | `+0.2184` | `+0.2467` | `-0.2748` | `+0.8445` | `0.8135` |
| `mass` | `raw` | `kta_linear` | `C4 - C1` | `-0.0293` | `-0.0280` | `-0.0937` | `+0.0225` | `0.1740` |
| `mass` | `raw` | `kta_linear` | `C5 - C1` | `-0.0583` | `-0.0525` | `-0.1240` | `+0.0064` | `0.0440` |
| `mass` | `raw` | `kta_linear` | `C5 - C4` | `-0.0290` | `-0.0244` | `-0.0635` | `+0.0100` | `0.0915` |
| `mass` | `standardized` | `kta_linear` | `C4 - C1` | `-0.0238` | `-0.0194` | `-0.0864` | `+0.0317` | `0.2840` |
| `mass` | `standardized` | `kta_linear` | `C5 - C1` | `-0.0325` | `-0.0244` | `-0.0933` | `+0.0306` | `0.2280` |
| `mass` | `standardized` | `kta_linear` | `C5 - C4` | `-0.0087` | `-0.0050` | `-0.0368` | `+0.0284` | `0.3780` |
| `calcification` | `raw` | `davies_bouldin` | `C4 - C1` | `+4.5025` | `+4.1380` | `+1.5895` | `+9.1043` | `1.0000` |
| `calcification` | `raw` | `davies_bouldin` | `C5 - C1` | `+3.8591` | `+3.5586` | `+1.4553` | `+6.6121` | `0.9995` |
| `calcification` | `raw` | `davies_bouldin` | `C5 - C4` | `-0.6434` | `-0.5795` | `-6.8125` | `+4.0498` | `0.4445` |
| `calcification` | `standardized` | `davies_bouldin` | `C4 - C1` | `+7.7928` | `+5.8202` | `+3.3364` | `+9.9203` | `1.0000` |
| `calcification` | `standardized` | `davies_bouldin` | `C5 - C1` | `+6.1562` | `+5.0097` | `+2.7111` | `+7.9214` | `1.0000` |
| `calcification` | `standardized` | `davies_bouldin` | `C5 - C4` | `-1.6366` | `-0.8105` | `-5.5868` | `+3.2791` | `0.3675` |
| `calcification` | `raw` = `std` | `fisher_j` | `C4 - C1` | `-0.8851` | `-0.9483` | `-1.8223` | `-0.2065` | `0.0080` |
| `calcification` | `raw` = `std` | `fisher_j` | `C5 - C1` | `-0.5305` | `-0.5681` | `-1.4780` | `+0.2982` | `0.0925` |
| `calcification` | `raw` = `std` | `fisher_j` | `C5 - C4` | `+0.3546` | `+0.3802` | `-0.3394` | `+1.1730` | `0.8520` |
| `calcification` | `raw` | `kta_linear` | `C4 - C1` | `-0.1506` | `-0.1464` | `-0.2366` | `-0.0647` | `0.0000` |
| `calcification` | `raw` | `kta_linear` | `C5 - C1` | `-0.1403` | `-0.1367` | `-0.2386` | `-0.0438` | `0.0015` |
| `calcification` | `raw` | `kta_linear` | `C5 - C4` | `+0.0103` | `+0.0096` | `-0.0453` | `+0.0700` | `0.6220` |
| `calcification` | `standardized` | `kta_linear` | `C4 - C1` | `-0.1575` | `-0.1476` | `-0.2357` | `-0.0662` | `0.0000` |
| `calcification` | `standardized` | `kta_linear` | `C5 - C1` | `-0.1480` | `-0.1402` | `-0.2391` | `-0.0477` | `0.0005` |
| `calcification` | `standardized` | `kta_linear` | `C5 - C4` | `+0.0095` | `+0.0074` | `-0.0355` | `+0.0539` | `0.6280` |

### 3.3 Intervalos bootstrap en la Familia A (`X14_bootstrap_kernel.csv`, $c = 1$)

| Subconjunto | Variante | Métrica | Comparación | `point` | `boot_mean` | `ci_low` | `ci_high` | `share_above_0` | `B` |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `mass` | `c=1` | `kta_centered` | `RBF` | `0.0595` | `0.0683` | `0.0211` | `0.1364` | `1.0000` | `2000` |
| `mass` | `c=1` | `kta_centered` | `C4` | `0.0735` | `0.1024` | `0.0974` | `0.1080` | `1.0000` | `2000` |
| `mass` | `c=1` | `kta_centered` | `C5` | `0.0746` | `0.1032` | `0.0968` | `0.1109` | `1.0000` | `2000` |
| `mass` | `c=1` | `kta_centered` | `C4 - RBF` | `+0.0140` | `+0.0341` | `-0.0313` | `+0.0800` | `0.8760` | `2000` |
| `mass` | `c=1` | `kta_centered` | `C5 - RBF` | `+0.0151` | `+0.0348` | `-0.0291` | `+0.0799` | `0.8875` | `2000` |
| `mass` | `c=1` | `kta_centered` | `C5 - C4` | `+0.0011` | `+0.0008` | `-0.0023` | `+0.0048` | `0.6345` | `2000` |
| `mass` | `c=1` | `effective_dimension` | `RBF` | `2.8196` | `2.6623` | `2.5466` | `2.7736` | `1.0000` | `2000` |
| `mass` | `c=1` | `effective_dimension` | `C4` | `184.0369` | `60.9855` | `54.1179` | `68.0077` | `1.0000` | `2000` |
| `mass` | `c=1` | `effective_dimension` | `C5` | `171.3176` | `59.7828` | `53.1697` | `66.6048` | `1.0000` | `2000` |
| `mass` | `c=1` | `effective_dimension` | `C4 - RBF` | `+181.2174` | `+58.3232` | `+51.4619` | `+65.3601` | `1.0000` | `2000` |
| `mass` | `c=1` | `effective_dimension` | `C5 - RBF` | `+168.4980` | `+57.1205` | `+50.5591` | `+63.9487` | `1.0000` | `2000` |
| `mass` | `c=1` | `effective_dimension` | `C5 - C4` | `-12.7194` | `-1.2027` | `-1.7217` | `-0.7245` | `0.0000` | `2000` |
| `mass` | `paper` | `g_min` | `C4` | `1.4328` | `1.2942` | `1.1815` | `1.4726` | `1.0000` | `200` |
| `mass` | `paper` | `g_min` | `C5` | `1.5113` | `1.3726` | `1.2231` | `1.5515` | `1.0000` | `200` |
| `mass` | `paper` | `g_min` | `C5 - C4` | `+0.0785` | `+0.0784` | `+0.0061` | `+0.1469` | `0.9850` | `200` |
| `calcification` | `c=1` | `kta_centered` | `RBF` | `0.1614` | `0.1692` | `0.0896` | `0.2619` | `1.0000` | `2000` |
| `calcification` | `c=1` | `kta_centered` | `C4` | `0.0768` | `0.1047` | `0.0970` | `0.1133` | `1.0000` | `2000` |
| `calcification` | `c=1` | `kta_centered` | `C5` | `0.0755` | `0.1038` | `0.0946` | `0.1140` | `1.0000` | `2000` |
| `calcification` | `c=1` | `kta_centered` | `C4 - RBF` | `-0.0845` | `-0.0644` | `-0.1540` | `+0.0146` | `0.0595` | `2000` |
| `calcification` | `c=1` | `kta_centered` | `C5 - RBF` | `-0.0859` | `-0.0654` | `-0.1544` | `+0.0137` | `0.0545` | `2000` |
| `calcification` | `c=1` | `kta_centered` | `C5 - C4` | `-0.0014` | `-0.0009` | `-0.0055` | `+0.0041` | `0.3320` | `2000` |
| `calcification` | `c=1` | `effective_dimension` | `RBF` | `2.5661` | `2.4426` | `2.3364` | `2.5451` | `1.0000` | `2000` |
| `calcification` | `c=1` | `effective_dimension` | `C4` | `187.7369` | `61.1071` | `54.3162` | `68.6409` | `1.0000` | `2000` |
| `calcification` | `c=1` | `effective_dimension` | `C5` | `167.5931` | `59.1679` | `52.7242` | `66.1958` | `1.0000` | `2000` |
| `calcification` | `c=1` | `effective_dimension` | `C4 - RBF` | `+185.1708` | `+58.6644` | `+51.8634` | `+66.1984` | `1.0000` | `2000` |
| `calcification` | `c=1` | `effective_dimension` | `C5 - RBF` | `+165.0270` | `+56.7253` | `+50.3533` | `+63.7487` | `1.0000` | `2000` |
| `calcification` | `c=1` | `effective_dimension` | `C5 - C4` | `-20.1438` | `-1.9391` | `-2.8077` | `-1.1708` | `0.0000` | `2000` |
| `calcification` | `paper` | `g_min` | `C4` | `1.3999` | `1.3140` | `1.2120` | `1.4347` | `1.0000` | `200` |
| `calcification` | `paper` | `g_min` | `C5` | `1.7006` | `1.4976` | `1.3656` | `1.5927` | `1.0000` | `200` |
| `calcification` | `paper` | `g_min` | `C5 - C4` | `+0.3007` | `+0.1836` | `+0.0993` | `+0.3096` | `1.0000` | `200` |

---

## 4. Decisiones tomadas y limitaciones documentadas
1. **Protocolo de remuestreo bootstrap estratificado por clase:** Para cada subconjunto se creó un generador `np.random.default_rng(SEED)` (`SEED = 42`) y se extrajeron con reemplazo $n_0$ índices de la clase benigna (`y01 == 0`) y $n_1$ de la clase maligna (`y01 == 1`), preservando exactamente el tamaño ($n = 200$) y la prevalencia de la submuestra de `train` en cada uno de los $B = 2000$ remuestreos. Los mismos arreglos de índices `idx` se usaron en el paso 3° (embeddings) y en el paso 4° (kernels, $B = 2000$ para KTA centrada y $d_{\text{eff}}$, y los primeros $B_g = 200$ para $g_{\min}$, que tardó 218.8 s en total).
2. **Estandarización fija en el bootstrap:** Conforme a la especificación, la media y desviación estándar por coordenada se ajustaron una sola vez por subconjunto y condición sobre todas las lesiones de `train` (`emb_train`, `split == 'train'`) usando desviación poblacional `np.std(..., axis=0)` (consistente con `StandardScaler` de scikit-learn en M7) y no se reajustaron dentro de cada remuestreo bootstrap.
3. **Efecto del remuestreo con reemplazo sobre la dimensión efectiva ($d_{\text{eff}}$):** Cada remuestreo de $N = 200$ lesiones contiene en promedio `126.67` lesiones únicas en masas (`113`–`139`) y `126.66` en calcificaciones (`112`–`142`). Las $\approx 73$ filas/columnas duplicadas en $K[\text{idx}][:, \text{idx}]$ anulan al menos $N - U \approx 73$ autovalores. Como los kernels cuánticos `C4` y `C5` a $c = 1$ son cercanos a la identidad ($K_Q \approx I_N$, $d_{\text{eff}}$ puntual de `184.0369` y `171.3176` en masas; `187.7369` y `167.5931` en calcificaciones), la concentración de la traza $\operatorname{Tr}(K^*) = N$ en los modos repetidos comprime su media bootstrap de $d_{\text{eff}}$ a `60.9855` y `59.7828` en masas (`61.1071` y `59.1679` en calcificaciones), mientras que para el kernel clásico `RBF` ($d_{\text{eff}}$ puntual `2.8196` y `2.5661`) apenas cambia (`2.6623` y `2.4426`). Por la misma razón (multiplicidades en la diagonal de $K_Q[\text{idx}][:, \text{idx}]$), la KTA centrada media bootstrap de `C4` y `C5` se desplaza de $\approx 0.074$–$0.077$ a $\approx 0.102$–$0.105$, permaneciendo siempre dentro de su IC 95 % percentil (criterio A6).
