# Reporte W3 · X13 — Métricas de los circuitos y vista en la esfera de Bloch

## 1. Qué se hizo

Se implementó y ejecutó de principio a fin el notebook descriptivo `Code/experiments/X13_Circuit_Metrics.ipynb` (en inglés, kernel `qml_cancer`, Qiskit `2.2.3`) empleando únicamente la partición de entrenamiento (`split == 'train'`, $1{,}318$ lesiones de masas y $1{,}546$ de calcificaciones) y la submuestra estratificada de $200$ lesiones (`Data/processed/m5/submuestra_{ft}.csv`). Se calcularon cinco bloques de métricas y tres figuras a 200 dpi:

1. **Recursos de circuito (`X13_recursos.csv`):** Profundidad, conteo total de compuertas, desglose por tipo y número de compuertas de dos qubits (`cx`) para `F4` (`zz_feature_map(12, reps=1)`), `F5` (`pauli_feature_map(12, reps=1, paulis=['Y','ZZ'])`), `A` (`real_amplitudes(12, reps=1)`, `'reverse_linear'`), `U4 = F4 ∘ A`, `U5 = F5 ∘ A` y los circuitos *compute-uncompute* del kernel (`K4` y `K5`, $F^\dagger(\mathbf{x}') \circ F(\mathbf{x})$ con dos entradas distintas), bajo tres configuraciones: (a) tal como los construye Qiskit (`raw_qiskit`), (b) transpilados todo-con-todo a `['rz','sx','x','cx']` con `optimization_level=3, seed_transpiler=42` (`all_to_all_opt3`) y (c) transpilados a una topología *heavy-hex* de 19 qubits (`CouplingMap.from_heavy_hex(3)` en `GenericBackendV2(num_qubits=19, coupling_map=cm, basis_gates=['rz','sx','x','cx'], seed=42)`, `optimization_level=3, seed_transpiler=42`), tanto con parámetros simbólicos (`symbolic`) como con parámetros numéricos asignados (`bound`).
2. **Expresividad (`X13_expresividad.csv`, `X13_expresividad.png`):** Divergencia $\mathrm{Expr} = D_{\mathrm{KL}}(\hat{P}_{\mathrm{circ}}(F) \parallel P_{\mathrm{Haar}}(F))$ con $75$ bins uniformes en $[0, 1]$, $5{,}000$ pares y $N = 2^{12} = 4096$, junto con la media $\mathbb{E}[F]$ frente a $1/N = 2.441406 \times 10^{-4}$ y el cociente de potencial de marco $R = \mathbb{E}[F^2] / (2/(N(N+1)))$, para `F4` y `F5` con (a) pares de lesiones reales de `train` y (b) $\mathbf{x} \sim \mathrm{Uniforme}[0, \pi]^{12}$ en $c \in \{1, 0.2, 0.02\}$, más `U4` y `U5` con pares reales a $c = 1$, incluyendo los controles de Haar y de circuito constante ($H^{\otimes 12}$).
3. **Capacidad de entrelazamiento de Meyer-Wallach (`X13_entrelazamiento.csv`):** $Q(\psi) = 2\bigl(1 - \frac{1}{12}\sum_{k=1}^{12}\mathrm{Tr}\,\rho_k^2\bigr)$ usando `qiskit.quantum_info.partial_trace` sobre todas las lesiones de `train` de ambos subconjuntos (`mass`: $1{,}318$; `calcification`: $1{,}546$) para `F4`, `F5`, `U4`, `U5` y $c \in \{1, 0.2, 0.02\}$, reportando media, desviación estándar y percentiles ($p_{05}, p_{25}, p_{50}, p_{75}, p_{95}$).
4. **Concentración exponencial contra el número de qubits (`X13_concentracion_n.csv`, `X13_concentracion_n.png`):** Kernels de fidelidad (`FidelityStatevectorKernel`) para $n = 2, \dots, 12$ con las primeras $n$ características (`x_01..x_n`) sobre las 200 lesiones de la submuestra a $c = 1.0$, reportando varianza, media y mediana fuera de la diagonal y la pendiente de $\log_{10}(\mathrm{Var})$ contra $n$.
5. **Vista en la esfera de Bloch (`X13_bloch_puntos.csv`, `X13_bloch.png`):** Vectores de Bloch $\mathbf{r}_k = (\langle X_k\rangle, \langle Y_k\rangle, \langle Z_k\rangle)$ y su longitud $|\mathbf{r}_k|$ para los 12 qubits en las 200 lesiones de la submuestra en `F4`, `F5`, `U4` y `U5` ($9{,}600$ filas por subconjunto, $19{,}200$ en total), y figura de 8 esferas 3D para el qubit 1 (`x_01`) distinguiendo lesiones benignas (`#008300`) y malignas (`#4a3aa7`).

---

## 2. Archivos producidos

- `Code/experiments/X13_Circuit_Metrics.ipynb`
- `Code/results/X13_recursos.csv`
- `Code/results/X13_expresividad.csv`
- `Code/results/X13_entrelazamiento.csv`
- `Code/results/X13_concentracion_n.csv`
- `Code/results/X13_bloch_puntos.csv`
- `Code/results/X13_verificaciones.csv`
- `Docs/Figures/X13_expresividad.png`
- `Docs/Figures/X13_concentracion_n.png`
- `Docs/Figures/X13_bloch.png`
- `Other/verificacion/noche_1113/salidas/REPORTE_W3.md`
- `Other/verificacion/noche_1113/salidas/DONE_W3`

---

## 3. Criterios de aceptación (A1–A7)

Las 51 verificaciones automatizadas en `Code/results/X13_verificaciones.csv` pasaron (`51/51 PASS`). Resumen por criterio:

| Criterio | Descripción | Valor obtenido | Tolerancia / Rango | Estado |
| :--- | :--- | :--- | :--- | :---: |
| **A1** | Control de Haar (5,000 pares con `random_statevector(4096)`): cociente de potencial de marco $R$ y $D_{\mathrm{KL}}$ pequeña | $R = 1.048196$, $D_{\mathrm{KL}} = 1.3428 \times 10^{-24}$, $\mathbb{E}[F]/(1/N) = 1.0282$ | $R \in [0.9, 1.1]$, $D_{\mathrm{KL}} < 0.05$ | **PASS** |
| **A1** | Control de circuito constante ($H^{\otimes 12}$): $F = 1$ en todos los 5,000 pares | $\max |F - 1| = 2.2204 \times 10^{-16}$ | $< 10^{-12}$ | **PASS** |
| **A2** | Control de Meyer-Wallach: estado producto $\|0\dots0\rangle \to Q = 0$ | $Q(\|0\dots0\rangle) = 0.0$ (error $0.0$) | $< 10^{-12}$ | **PASS** |
| **A2** | Control de Meyer-Wallach: estado GHZ de 12 qubits $\to Q = 1$ | $Q(\mathrm{GHZ}_{12}) = 1.0$ (error $0.0$) | $< 10^{-12}$ | **PASS** |
| **A3** | Coherencia Bloch–Meyer-Wallach en las 200 lesiones para `F4` y `F5`: $Q_{\mathrm{traza}} = 1 - \frac{1}{12}\sum_k \|\mathbf{r}_k\|^2$ | `mass`: $\max\|\Delta Q\| = 6.11 \times 10^{-15}$ (`F4`), $1.28 \times 10^{-14}$ (`F5`); `calc`: $6.22 \times 10^{-15}$ (`F4`), $2.34 \times 10^{-14}$ (`F5`) | $< 10^{-10}$ | **PASS** |
| **A4** | Para `F4` (sin ansatz), $\langle Z_k\rangle = 0$ en todas las lesiones y qubits (H-013) | Submuestra 200: $\max\|\langle Z_k\rangle\| = 1.62 \times 10^{-16}$ (`mass`), $2.23 \times 10^{-16}$ (`calc`); train completo: $1.86 \times 10^{-16}$ (`mass`), $2.45 \times 10^{-16}$ (`calc`) | $< 10^{-12}$ | **PASS** |
| **A5** | Para `U4` y `U5`, $\langle Z_k\rangle = \text{columnas } \mathrm{C4\_k} / \mathrm{C5\_k}$ de `Data/processed/m5/emb_{ft}.parquet` en las 200 lesiones | `mass`: $\max\|\Delta\| = 0.0$ (`U4`), $0.0$ (`U5`); `calc`: $0.0$ (`U4`), $0.0$ (`U5`) | $< 10^{-10}$ | **PASS** |
| **A6** | Para `F4` y `F5`, $(\langle X_k\rangle, \langle Y_k\rangle, \langle Z_k\rangle) = \text{columnas } \mathrm{P4\_*} / \mathrm{P5\_*}$ de `Data/processed/x12/readouts_{ft}.parquet` en las 200 lesiones | `mass`: $\max\|\Delta\| = 1.19 \times 10^{-16}$ (`F4`), $5.55 \times 10^{-15}$ (`F5`); `calc`: $1.09 \times 10^{-16}$ (`F4`), $5.11 \times 10^{-15}$ (`F5`) | $< 10^{-10}$ | **PASS** |
| **A7** | Concentración: el kernel con $n = 12$ coincide con `K_Q_C4_c1.0` y `K_Q_C5_c1.0` de `Data/processed/m5/kernels_{ft}.npz` | `mass`: $\max\|\Delta K\| = 0.0$ (`C4`), $0.0$ (`C5`); `calc`: $0.0$ (`C4`), $0.0$ (`C5`) | $< 10^{-10}$ | **PASS** |

### Confirmación sobre las columnas de X12 (Criterio A6)

En `Data/processed/x12/readouts_mass.parquet` y `readouts_calcification.parquet`, los nombres exactos de las columnas son:
- Para `F4` (`P4`): `P4_X_01..P4_X_12`, `P4_Y_01..P4_Y_12`, `P4_Z_01..P4_Z_12` (índice de qubit en base 1 con dos dígitos `01..12`, correspondiente a `q_0..q_11`, agrupado primero por eje de Pauli `X`, `Y`, `Z` y dentro de cada eje en orden creciente de qubit).
- Para `F5` (`P5`): `P5_X_01..P5_X_12`, `P5_Y_01..P5_Y_12`, `P5_Z_01..P5_Z_12` con el mismo ordenamiento.
- Aunque en el experimento X12 la variante `P4` descartó las 12 columnas `Z` al alimentar el perceptrón multicapa (por tener varianza nula según H-013), el archivo `.parquet` conserva las 36 columnas completas (`P4_X_01..12`, `P4_Y_01..12`, `P4_Z_01..12`), las cuales coinciden con $(\langle X_k\rangle, \langle Y_k\rangle, \langle Z_k\rangle)$ de `F4` hasta precisión de máquina ($\le 1.19 \times 10^{-16}$).

---

## 4. Resumen de resultados numéricos principales

- **Sobrecosto de conectividad heavy-hex (`X13_recursos.csv`, modo `symbolic`):**
  - `A`: `11` `cx` en `raw_qiskit`, `11` `cx` en `all_to_all_opt3` (profundidad `19`) y `11` `cx` en `heavy_hex_opt3` (profundidad `19`), sobrecosto de `0` `cx` (`1.0000x`, `+0.00%`), ya que una cadena lineal de 12 qubits se incrusta sin SWAPs en la topología heavy-hex de 19 qubits.
  - `F4` y `F5`: pasan de `132` `cx` en `all_to_all_opt3` (profundidades `67` y `69`) a `239` `cx` en `heavy_hex_opt3` (profundidades `181` y `183`), un sobrecosto de `+107` `cx` (`1.8106x`, `+81.06%`).
  - `U4` y `U5`: pasan de `143` `cx` en `all_to_all_opt3` (profundidades `86` y `88`) a `294` `cx` en `heavy_hex_opt3` (profundidades `243` y `245`), un sobrecosto de `+151` `cx` (`2.0559x`, `+105.59%`).
  - `K4` y `K5` ($F^\dagger(\mathbf{x}') \circ F(\mathbf{x})$): tienen `264` `cx` en `raw_qiskit`, `262` `cx` en `all_to_all_opt3` (los dos `CX(10,11)` contiguos en la frontera $F$–$F^\dagger$ se cancelan) y `537` `cx` en `heavy_hex_opt3` (profundidades `440` y `432`), un sobrecosto de `+275` `cx` (`2.0496x`, `+104.96%`).
- **Expresividad (`X13_expresividad.csv`):**
  - En $\mathbf{x} \sim \mathrm{Uniforme}[0, \pi]^{12}$ a $c = 1$: `F4` alcanza $D_{\mathrm{KL}} = 0.00909$, $\mathbb{E}[F]/(1/N) = 6.743$, $R = 34.19$; `F5` alcanza $D_{\mathrm{KL}} = 0.24153$, $\mathbb{E}[F]/(1/N) = 1.124$, $R = 41.50$.
  - Con pares reales de `train` (`real_train`) a $c = 1$: en masas, `F4` (y `U4`) obtiene $D_{\mathrm{KL}} = 3.7663$, $\mathbb{E}[F] = 0.004091$ ($16.76/N$), $R = 497.92$, y `F5` (y `U5`) obtiene $D_{\mathrm{KL}} = 8.0274$, $\mathbb{E}[F] = 0.002956$ ($12.11/N$), $R = 1740.69$; en calcificaciones, `F4` (y `U4`) obtiene $D_{\mathrm{KL}} = 3.7757$, $\mathbb{E}[F] = 0.004291$ ($17.58/N$), $R = 459.19$, y `F5` (y `U5`) obtiene $D_{\mathrm{KL}} = 10.1920$, $\mathbb{E}[F] = 0.003524$ ($14.43/N$), $R = 2376.81$.
- **Entrelazamiento de Meyer-Wallach (`X13_entrelazamiento.csv`):**
  - A $c = 1.0$, `F4` produce entrelazamiento casi máximo sobre el conjunto de entrenamiento (`mass`: media $0.9646 \pm 0.0985$, mediana $0.9995$; `calcification`: media $0.9757 \pm 0.0515$, mediana $0.9989$), mientras que `F5` sin ansatz presenta un entrelazamiento intermedio (`mass`: media $0.4280 \pm 0.1586$, mediana $0.4125$; `calcification`: media $0.4433 \pm 0.1703$, mediana $0.4456$) porque las rotaciones $R_Y(2x_k)$ de primer orden desplazan los estados hacia los polos $|0\rangle, |1\rangle$ antes de las interacciones diagonales $ZZ$. Al aplicar el ansatz fijo (`U5`), $Q$ sube a $0.9020 \pm 0.0502$ (`mass`) y $0.9129 \pm 0.0534$ (`calcification`).
- **Concentración exponencial con $n$ (`X13_concentracion_n.csv`):**
  - La pendiente lineal de $\log_{10}(\mathrm{Var})$ frente a $n \in \{2, \dots, 12\}$ es $-0.3043$ (`mass C4`, factor $0.4962$ por qubit), $-0.2559$ (`mass C5`, factor $0.5547$ por qubit), $-0.3281$ (`calcification C4`, factor $0.4698$ por qubit) y $-0.2437$ (`calcification C5`, factor $0.5705$ por qubit).

---

## 5. Decisiones tomadas y limitaciones

1. **Circuitos simbólicos vs. numéricos en `X13_recursos.csv`:** A nivel `optimization_level=3`, el pase de síntesis de bloques de 2 qubits de Qiskit (KAK) fusiona compuertas cuando los ángulos numéricos están ligados (`bound`), reduciendo en 1 `cx` el circuito `U4`/`U5` en todo-con-todo (`142` vs `143`). Para documentar de forma transparente tanto el conteo estructural independiente de la instancia como el conteo con parámetros evaluados, se reportan ambas modalidades (`parameter_mode = 'symbolic'` y `'bound'`) en `X13_recursos.csv`.
2. **Muestreo de pares reales en expresividad (`X13_expresividad.csv`):** Se muestrearon $5{,}000$ pares sin reemplazo tanto sobre el conjunto completo de entrenamiento (`real_train`, $\binom{1318}{2}$ en masas y $\binom{1546}{2}$ en calcificaciones) como sobre la submuestra de 200 lesiones (`real_subsample_200`, $\binom{200}{2} = 19{,}900$, que coincide exactamente con las entradas fuera de la diagonal del kernel de M6). Ambos regímenes quedaron registrados en `X13_expresividad.csv`.
3. **Resolución del histograma de Sim et al. para $N = 2^{12}$:** Con $N = 4096$ y $75$ bins uniformes en $[0, 1]$, la masa analítica de Haar en el primer bin $[0, 1/75]$ es $1 - (74/75)^{4095} \approx 1$, y a partir del bin 22 la probabilidad analítica cae por debajo de $\approx 10^{-308}$ (underflow en IEEE-754 float64). Por ello se aplicó un piso numérico $\epsilon = 10^{-300}$ para que $D_{\mathrm{KL}}$ esté bien definida en todos los casos y se complementó con $\mathbb{E}[F]/(1/N)$ y el cociente de potencial de marco $R = \mathbb{E}[F^2] / (2/(N(N+1)))$, que no dependen del tamaño de bin.

---

## 6. Verificación de limpieza del repositorio (`git status --short`)

Se ejecutó `git status --short` en la raíz del repositorio compartido (donde también corren otros workers de la ronda `noche_1113`) y se confirmó que por parte de la tarea W3 únicamente se crearon las salidas permitidas (`X13_*`, `REPORTE_W3.md` y `DONE_W3`), sin modificar ningún archivo preexistente:

```text
?? Code/experiments/X13_Circuit_Metrics.ipynb
?? Code/results/X13_bloch_puntos.csv
?? Code/results/X13_concentracion_n.csv
?? Code/results/X13_entrelazamiento.csv
?? Code/results/X13_expresividad.csv
?? Code/results/X13_recursos.csv
?? Code/results/X13_verificaciones.csv
?? Docs/Figures/X13_bloch.png
?? Docs/Figures/X13_concentracion_n.png
?? Docs/Figures/X13_expresividad.png
?? Other/verificacion/noche_1113/salidas/DONE_W3
?? Other/verificacion/noche_1113/salidas/REPORTE_W3.md
```
