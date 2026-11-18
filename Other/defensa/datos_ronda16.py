# Matrices de confusión del MLP del M7 en el conjunto de prueba (umbral 0.5, D-036), para el anexo de la ronda 16.
#
# Ejecutar con el entorno qml_cancer desde la raíz del repositorio:
#   /opt/anaconda3/envs/qml_cancer/bin/python Other/defensa/datos_ronda16.py
#
# No vuelve a usar el test: lee las predicciones ya guardadas por 7_Classification
# (Data/processed/m7/predicciones.parquet, análisis «main») y comprueba que accuracy, precisión, recall y AUC
# coinciden con Code/results/8_tabla_clasificacion.csv antes de escribir datos_ronda16.json.
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score

RAIZ = Path(__file__).resolve().parents[2]
pred = pd.read_parquet(RAIZ / 'Data/processed/m7/predicciones.parquet')
tabla = pd.read_csv(RAIZ / 'Code/results/8_tabla_clasificacion.csv')
prueba = pred[(pred.analysis == 'main') & (pred.split == 'test')]

salida = {}
for (ft, cond), g in prueba.groupby(['finding_type', 'condition']):
    y = g.label.to_numpy()
    yhat = (g.prob.to_numpy() >= 0.5).astype(int)
    assert ((g.prob.to_numpy() > 0.5).astype(int) == yhat).all()   # ninguna probabilidad cae justo en 0.5
    vn = int(((y == 0) & (yhat == 0)).sum())
    fp = int(((y == 0) & (yhat == 1)).sum())
    fn = int(((y == 1) & (yhat == 0)).sum())
    vp = int(((y == 1) & (yhat == 1)).sum())
    ref = tabla[(tabla.finding_type == ft) & (tabla.condition == cond)].iloc[0]
    assert np.isclose((vp + vn) / len(y), ref.test_accuracy)
    assert np.isclose(vp / (vp + fp), ref.test_precision)
    assert np.isclose(vp / (vp + fn), ref.test_recall)
    assert np.isclose(roc_auc_score(y, g.prob), ref.test_auc)
    salida.setdefault(ft, {})[cond] = {
        'n': len(y), 'benignas': vn + fp, 'malignas': fn + vp,
        'VN': vn, 'FP': fp, 'FN': fn, 'VP': vp,
        'sensibilidad': round(vp / (vp + fn), 3), 'especificidad': round(vn / (vn + fp), 3),
        'exactitud': round((vp + vn) / len(y), 3), 'auc': round(float(ref.test_auc), 3),
    }

destino = Path(__file__).with_name('datos_ronda16.json')
destino.write_text(json.dumps(salida, ensure_ascii=False, indent=2), encoding='utf-8')
for ft in ('mass', 'calcification'):
    for cond, d in salida[ft].items():
        print(f"{ft:13s} {cond}  VN {d['VN']:3d}  FP {d['FP']:3d}  FN {d['FN']:3d}  VP {d['VP']:3d}  "
              f"sens {d['sensibilidad']:.3f}  esp {d['especificidad']:.3f}  exact {d['exactitud']:.3f}")
print('Escrito', destino.relative_to(RAIZ))
