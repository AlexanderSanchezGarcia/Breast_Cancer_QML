"""Matrices de confusión del MLP del M7 en el conjunto de prueba oficial (umbral 0.5, D-036). H-063.

No vuelve a usar el test: lee las predicciones que guardó 7_Classification
(Data/processed/m7/predicciones.parquet, análisis «main») y comprueba que exactitud, precisión, recall, F1 y AUC
coinciden con Code/results/8_tabla_clasificacion.csv antes de escribir nada.

Salidas:
    Code/results/8_matrices_confusion.csv
    Docs/Figures/M7_confusion.png

Uso:
    /opt/anaconda3/envs/qml_cancer/bin/python Code/tools/matrices_confusion.py
"""
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import to_rgb
from sklearn.metrics import roc_auc_score

ROOT = Path(__file__).resolve().parents[2]
PRED = ROOT / 'Data/processed/m7/predicciones.parquet'
TABLA = ROOT / 'Code/results/8_tabla_clasificacion.csv'
CSV = ROOT / 'Code/results/8_matrices_confusion.csv'
FIG = ROOT / 'Docs/Figures/M7_confusion.png'

UMBRAL = 0.5
SUBCONJUNTOS = [('mass', 'Masas'), ('calcification', 'Calcificaciones')]
CONDICIONES = ['C1', 'C2', 'C3', 'C4', 'C5']
COLORES = {'C1': '#2D4DF2', 'C2': '#6F86F6', 'C3': '#A9B7FA', 'C4': '#E8622C', 'C5': '#1A9E77'}


def calcular():
    pred = pd.read_parquet(PRED)
    tabla = pd.read_csv(TABLA)
    prueba = pred[(pred.analysis == 'main') & (pred.split == 'test')]
    filas = []
    for ft, _ in SUBCONJUNTOS:
        for cond in CONDICIONES:
            g = prueba[(prueba.finding_type == ft) & (prueba.condition == cond)]
            y = g.label.to_numpy()
            p = g.prob.to_numpy()
            yhat = (p >= UMBRAL).astype(int)
            assert ((p > UMBRAL).astype(int) == yhat).all(), 'una probabilidad cae justo en el umbral'
            vn = int(((y == 0) & (yhat == 0)).sum())
            fp = int(((y == 0) & (yhat == 1)).sum())
            fn = int(((y == 1) & (yhat == 0)).sum())
            vp = int(((y == 1) & (yhat == 1)).sum())
            sens, esp = vp / (vp + fn), vn / (vn + fp)
            prec, exact = vp / (vp + fp), (vp + vn) / len(y)
            f1 = 2 * prec * sens / (prec + sens)
            ref = tabla[(tabla.finding_type == ft) & (tabla.condition == cond)].iloc[0]
            assert np.allclose([exact, prec, sens, f1, roc_auc_score(y, p)],
                               [ref.test_accuracy, ref.test_precision, ref.test_recall, ref.test_f1, ref.test_auc])
            filas.append({'finding_type': ft, 'condition': cond, 'n': len(y), 'benign': vn + fp, 'malignant': fn + vp,
                          'tn': vn, 'fp': fp, 'fn': fn, 'tp': vp, 'sensitivity': sens, 'specificity': esp,
                          'precision': prec, 'accuracy': exact, 'auc': float(ref.test_auc), 'threshold': UMBRAL})
    return pd.DataFrame(filas)


def dibujar(df):
    plt.rcParams.update({'font.size': 10, 'font.family': 'DejaVu Sans'})
    fig, ejes = plt.subplots(2, 5, figsize=(13, 6.2))
    for i, (ft, nombre) in enumerate(SUBCONJUNTOS):
        for j, cond in enumerate(CONDICIONES):
            ax = ejes[i, j]
            r = df[(df.finding_type == ft) & (df.condition == cond)].iloc[0]
            m = np.array([[r.tn, r.fp], [r.fn, r.tp]])
            filas = m / m.sum(axis=1, keepdims=True)            # proporción de cada clase real
            base = np.array(to_rgb(COLORES[cond]))
            color = 1 - filas[..., None] * (1 - base)            # de blanco (0 %) al color de la condición (100 %)
            ax.imshow(color, interpolation='nearest')
            for a in range(2):
                for b in range(2):
                    oscuro = float(color[a, b] @ [0.2126, 0.7152, 0.0722]) < 0.5   # luminancia de la celda
                    ax.text(b, a - 0.08, f'{m[a, b]}', ha='center', va='center', fontsize=14, fontweight='bold',
                            color='white' if oscuro else '#00002E')
                    ax.text(b, a + 0.24, f'{100 * filas[a, b]:.0f}%', ha='center', va='center', fontsize=9,
                            color='white' if oscuro else '#505468')
            ax.set_xticks([0, 1], ['Benigna', 'Maligna'])
            ax.set_yticks([0, 1], ['Benigna', 'Maligna'] if j == 0 else ['', ''])
            ax.tick_params(length=0)
            for borde in ax.spines.values():
                borde.set_visible(False)
            ax.set_title(f'{cond}\nsens. {r.sensitivity:.3f} · esp. {r.specificity:.3f}', fontsize=10,
                         color='#00002E')
            if j == 0:
                ax.set_ylabel(f'{nombre}\nclase real', fontsize=11)
            if i == 1:
                ax.set_xlabel('clase predicha')
    fig.tight_layout()
    FIG.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG, dpi=200, bbox_inches='tight', facecolor='white')
    plt.close(fig)


def main():
    df = calcular()
    df.to_csv(CSV, index=False)
    dibujar(df)
    for _, r in df.iterrows():
        print(f'{r.finding_type:13s} {r.condition}  VN {r.tn:3d}  FP {r.fp:3d}  FN {r.fn:3d}  VP {r.tp:3d}  '
              f'sens {r.sensitivity:.3f}  esp {r.specificity:.3f}')
    print('Escritos', CSV.relative_to(ROOT), 'y', FIG.relative_to(ROOT))


if __name__ == '__main__':
    main()
