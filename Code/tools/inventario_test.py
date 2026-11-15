"""Inventario de comparaciones en el conjunto de prueba y corrección de Holm-Bonferroni (Tarea W4).

Lee exclusivamente los archivos CSV de diferencias en prueba ya existentes en Code/results/
(sin recalcular predicciones ni remuestreos sobre el conjunto de prueba) y aplica la
corrección escalonada de Holm-Bonferroni (alfa = 0.05) en tres familias anidadas:
  - F1 (principal): Code/results/7_test_diferencias.csv, group == 'main' (14 pruebas:
    las 8 comparaciones de C2, C3, C4 y C5 frente a C1 en masas y calcificaciones,
    más las 6 filas adicionales 'main' del archivo: C4 - C3, C5 - C3 y C5 - C4).
  - F2 (principal + sensibilidad): F1 más las 30 filas group == 'sensitivity' de
    Code/results/7_test_diferencias.csv (reps = 2 y k = 8 de X3), totalizando 44 pruebas.
  - F3 (todas): F2 más todas las comparaciones de prueba de los demás experimentos:
    X4 (X4_test_diferencias.csv, 22 pruebas), X6 (X6_diferencias.csv con evaluation == 'test',
    2 pruebas), X8 (X8_test_diferencias.csv, 8 pruebas), X10 (X10_test_diferencias.csv,
    122 pruebas) y X12 (X12_test_diferencias.csv, 24 pruebas), totalizando 222 pruebas.

Escribe: Code/results/uso_test_holm.csv
Uso: /opt/anaconda3/envs/qml_cancer/bin/python Code/tools/inventario_test.py
"""

from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RES = ROOT / "Code" / "results"
OUT_CSV = RES / "uso_test_holm.csv"
ALPHA = 0.05
B_DEFAULT = 2000


def p_bilateral_bootstrap(share_above_0: float, B: int = B_DEFAULT) -> float:
    """Valor p bilateral bootstrap con piso 1/B: p = max(1/B, min(1, 2 * min(s, 1 - s)))."""
    s = float(share_above_0)
    p = min(1.0, 2.0 * min(s, 1.0 - s))
    return max(1.0 / float(B), round(p, 10))


def holm_bonferroni(p_values) -> np.ndarray:
    """Procedimiento escalonado de Holm-Bonferroni implementado a mano.

    Dado un vector p de longitud m:
      1. Ordena los valores p de menor a mayor (con desempate estable mergesort):
         p_(1) <= p_(2) <= ... <= p_(m).
      2. Calcula q_(i) = min(1, (m - i + 1) * p_(i)) para i = 1, ..., m (1-indexado).
      3. Impone monotonía acumulada: p_holm_(i) = max_{j <= i} q_(j).
      4. Devuelve los valores ajustados en el orden original.
    """
    p = np.asarray(p_values, dtype=float)
    m = len(p)
    if m == 0:
        return np.array([], dtype=float)
    order = np.argsort(p, kind="mergesort")
    p_sorted = p[order]
    adj_sorted = np.empty(m, dtype=float)
    running_max = 0.0
    for i in range(m):
        candidate = min(1.0, (m - i) * p_sorted[i])
        if candidate > running_max:
            running_max = candidate
        adj_sorted[i] = running_max
    adj = np.empty(m, dtype=float)
    adj[order] = np.round(adj_sorted, 10)
    return adj


def verify_holm() -> None:
    """Verifica la implementación manual contra el caso de prueba A2 y statsmodels (si existe)."""
    test_p = [0.01, 0.04, 0.03, 0.005]
    expected = [0.03, 0.06, 0.06, 0.02]
    got = holm_bonferroni(test_p)
    if not np.allclose(got, expected, atol=1e-12):
        raise AssertionError(f"Fallo en caso de prueba A2: esperado {expected}, obtenido {got.tolist()}")
    print(f"[A2] Caso de prueba verificado: p = {test_p} -> p_holm = {got.tolist()}")

    try:
        from statsmodels.stats.multitest import multipletests  # type: ignore

        _, sm_adj, _, _ = multipletests(test_p, alpha=ALPHA, method="holm")
        if not np.allclose(got, sm_adj, atol=1e-12):
            raise AssertionError(
                f"Discrepancia con statsmodels: manual={got.tolist()} vs statsmodels={sm_adj.tolist()}"
            )
        print("[A2] Verificado adicionalmente contra statsmodels.stats.multitest.multipletests(method='holm').")
    except ImportError:
        print("[A2] statsmodels no está instalado en el entorno; verificación completada con el caso de prueba exacto.")


def load_base_comparisons() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Carga las comparaciones de prueba de los CSV existentes y construye las tablas base de F1, F2 y F3."""
    # 1. Módulo 7 (y sensibilidad de M7 + X3 k=8)
    d7 = pd.read_csv(RES / "7_test_diferencias.csv")
    rows_f1 = []
    for r in d7[d7["group"] == "main"].itertuples():
        rows_f1.append(
            {
                "experiment": "M7",
                "csv": "7_test_diferencias.csv",
                "finding_type": r.finding_type,
                "comparison": r.comparison,
                "mean_difference": float(r.mean_difference),
                "ci_low": float(r.ci_low),
                "ci_high": float(r.ci_high),
                "share_above_0": float(r.share_above_0),
                "B": B_DEFAULT,
            }
        )

    rows_sens = []
    for r in d7[d7["group"] == "sensitivity"].itertuples():
        exp_label = "X3" if "(k8)" in r.comparison else "M7_sens"
        rows_sens.append(
            {
                "experiment": exp_label,
                "csv": "7_test_diferencias.csv",
                "finding_type": r.finding_type,
                "comparison": r.comparison,
                "mean_difference": float(r.mean_difference),
                "ci_low": float(r.ci_low),
                "ci_high": float(r.ci_high),
                "share_above_0": float(r.share_above_0),
                "B": B_DEFAULT,
            }
        )

    # 2. Experimento X4 (QSVM y 67 features)
    dx4 = pd.read_csv(RES / "X4_test_diferencias.csv")
    rows_x4 = []
    for r in dx4.itertuples():
        rows_x4.append(
            {
                "experiment": "X4",
                "csv": "X4_test_diferencias.csv",
                "finding_type": r.finding_type,
                "comparison": r.comparison,
                "mean_difference": float(r.mean_difference),
                "ci_low": float(r.ci_low),
                "ci_high": float(r.ci_high),
                "share_above_0": float(r.share_above_0),
                "B": B_DEFAULT,
            }
        )

    # 3. Experimento X6 (búsqueda anidada de ventaja; solo filas con evaluation == 'test')
    dx6 = pd.read_csv(RES / "X6_diferencias.csv")
    dx6_te = dx6[dx6["evaluation"] == "test"]
    rows_x6 = []
    for r in dx6_te.itertuples():
        rows_x6.append(
            {
                "experiment": "X6",
                "csv": "X6_diferencias.csv",
                "finding_type": r.finding_type,
                "comparison": r.comparison,
                "mean_difference": float(r.mean_difference),
                "ci_low": float(r.ci_low),
                "ci_high": float(r.ci_high),
                "share_above_0": float(r.share_above_0),
                "B": B_DEFAULT,
            }
        )

    # 4. Experimento X8 (theta entrenado)
    dx8 = pd.read_csv(RES / "X8_test_diferencias.csv")
    rows_x8 = []
    for r in dx8.itertuples():
        rows_x8.append(
            {
                "experiment": "X8",
                "csv": "X8_test_diferencias.csv",
                "finding_type": r.finding_type,
                "comparison": r.comparison,
                "mean_difference": float(r.mean_difference),
                "ci_low": float(r.ci_low),
                "ci_high": float(r.ci_high),
                "share_above_0": float(r.share_above_0),
                "B": B_DEFAULT,
            }
        )

    # 5. Experimento X10 (clasificadores de árboles)
    dx10 = pd.read_csv(RES / "X10_test_diferencias.csv")
    rows_x10 = []
    for r in dx10.itertuples():
        rows_x10.append(
            {
                "experiment": "X10",
                "csv": "X10_test_diferencias.csv",
                "finding_type": r.finding_type,
                "comparison": f"{r.first} - {r.second}",
                "mean_difference": float(r.mean_difference),
                "ci_low": float(r.ci_low),
                "ci_high": float(r.ci_high),
                "share_above_0": float(r.share_above_0),
                "B": B_DEFAULT,
            }
        )

    # 6. Experimento X12 (lecturas más ricas del estado)
    dx12 = pd.read_csv(RES / "X12_test_diferencias.csv")
    rows_x12 = []
    for r in dx12.itertuples():
        rows_x12.append(
            {
                "experiment": "X12",
                "csv": "X12_test_diferencias.csv",
                "finding_type": r.finding_type,
                "comparison": r.comparison,
                "mean_difference": float(r.difference),
                "ci_low": float(r.ci_low),
                "ci_high": float(r.ci_high),
                "share_above_0": float(r.share_above_0),
                "B": B_DEFAULT,
            }
        )

    df_f1 = pd.DataFrame(rows_f1)
    df_f2 = pd.DataFrame(rows_f1 + rows_sens)
    df_f3 = pd.DataFrame(rows_f1 + rows_sens + rows_x4 + rows_x6 + rows_x8 + rows_x10 + rows_x12)
    return df_f1, df_f2, df_f3


def evaluate_family(df: pd.DataFrame, family_name: str) -> pd.DataFrame:
    """Añade family, p_raw, p_holm, sig_raw y sig_holm a la tabla de una familia."""
    out = df.copy()
    out.insert(0, "family", family_name)
    out["p_raw"] = [p_bilateral_bootstrap(s, b) for s, b in zip(out["share_above_0"], out["B"])]
    out["p_holm"] = holm_bonferroni(out["p_raw"].to_numpy())
    out["sig_raw"] = out["p_raw"] < ALPHA
    out["sig_holm"] = out["p_holm"] < ALPHA
    cols = [
        "family",
        "experiment",
        "csv",
        "finding_type",
        "comparison",
        "mean_difference",
        "ci_low",
        "ci_high",
        "share_above_0",
        "B",
        "p_raw",
        "p_holm",
        "sig_raw",
        "sig_holm",
    ]
    return out[cols]


def main() -> None:
    verify_holm()
    df_f1_raw, df_f2_raw, df_f3_raw = load_base_comparisons()

    f1 = evaluate_family(df_f1_raw, "F1")
    f2 = evaluate_family(df_f2_raw, "F2")
    f3 = evaluate_family(df_f3_raw, "F3")

    full_df = pd.concat([f1, f2, f3], ignore_index=True)
    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    full_df.to_csv(OUT_CSV, index=False, float_format="%.10g")
    print(f"\nArchivo generado: {OUT_CSV} ({len(full_df)} filas totales)")

    for fam_df, label in [(f1, "F1 (principal, 14 filas 'main')"), (f2, "F2 (principal + sensibilidad, 44 filas)"), (f3, "F3 (todas, 222 filas)")]:
        n_total = len(fam_df)
        n_raw = int(fam_df["sig_raw"].sum())
        n_holm = int(fam_df["sig_holm"].sum())
        changed = fam_df[fam_df["sig_raw"] & ~fam_df["sig_holm"]]
        print(f"  - {label}: m = {n_total}, sig_raw = {n_raw}, sig_holm = {n_holm}, pierden significancia = {len(changed)}")

    # Subconjunto estricto de 8 pruebas frente a C1 en F1 (informativo)
    f1_vs_c1 = df_f1_raw[df_f1_raw["comparison"].str.endswith("C1 (main)")].copy()
    f1_vs_c1_eval = evaluate_family(f1_vs_c1, "F1_vs_C1")
    print(
        f"  - [Informativo] F1 restringida a las 8 pruebas frente a C1: "
        f"m = {len(f1_vs_c1_eval)}, sig_raw = {int(f1_vs_c1_eval['sig_raw'].sum())}, "
        f"sig_holm = {int(f1_vs_c1_eval['sig_holm'].sum())}"
    )


if __name__ == "__main__":
    main()
