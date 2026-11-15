# Acceso a los datos reales de las escenas. Las escenas toman TODAS sus cifras de aquí:
# ninguna escena escribe un número del trabajo a mano.
# Los archivos de datos/ los genera preparar_datos.py a partir de Data/ y Code/results/.
import json
from pathlib import Path

import numpy as np
import pandas as pd

_DIR = Path(__file__).resolve().parent / 'datos'
_RES = json.load(open(_DIR / 'resumen.json', encoding='utf-8'))


def kernel(nombre):
    """Matriz 40x40 de 40 lesiones de masas: 20 benignas (índices 0-19) y 20 malignas (20-39).
    nombre: 'RBF', 'C5' o 'C4_c<c>' con c en c_valores(), p. ej. 'C4_c1.0' o 'C4_c0.02'."""
    return np.load(_DIR / 'kernels_40_masas.npz')[nombre]


def c_valores():
    """Escalas angulares del barrido, de mayor a menor: [1.0, 0.5, 0.2, 0.1, 0.05, 0.02]."""
    return list(_RES['c_valores'])


def mediana_kernel(nombre):
    """Mediana fuera de la diagonal sobre las 200 lesiones de masas del M6 (la cifra que se reporta)."""
    return _RES['medianas_kernel_200'][nombre]


def lesion():
    """Una lesión real de masas: 'x' (sus 12 ángulos en [0, pi]), 'z_c4' (sus 12 <Z_i> en C4)
    y 'kernel_c4_con_otra' (su valor de kernel C4 con otra lesión real)."""
    return dict(_RES['lesion'])


def estado_lesion():
    """Estado real tras el feature map de C4 (sin ansatz) de la lesión de lesion() ('_a') y de la otra ('_b').
    'prob_*': las 4,096 probabilidades, que valen TODAS exactamente 1/4096 (no distinguen lesiones).
    'fase_*': las 4,096 fases en (-pi, pi], relativas a la componente |0...0>: ahí está la información.
    La fidelidad es |media(exp(i(fase_a - fase_b)))|^2 = lesion()['kernel_c4_con_otra']."""
    d = np.load(_DIR / 'estado_lesion.npz')
    return {k: d[k] for k in ('prob_a', 'prob_b', 'fase_a', 'fase_b')}


def x11():
    """Curva de X11, kernel proyectado en masas: columnas alpha, quantum_auc, classical_auc,
    difference, ci_low, ci_high, quantum_wins (IC 95 % de la diferencia por encima de 0)."""
    return pd.read_csv(_DIR / 'x11_masas_proyectado.csv')


def x11_umbral():
    """alpha* por subconjunto y kernel: claves 'mass|ZZ full (C4)', 'calcification|Projected (ZZ full)', etc."""
    return dict(_RES['x11_umbral'])


def disparos():
    """Kernel con 1,024 disparos a c = 1. Claves 'mass_C4', 'calcification_C5', etc.:
    'mediana' (valor típico del kernel) y 'lee_cero_1024' (fracción de pares que se leen exactamente 0)."""
    return dict(_RES['disparos'])


def pipeline():
    """Conteos del trabajo (lesiones, pacientes, masas, calcificaciones, entrenamiento, prueba,
    caracteristicas, seleccionadas) y los nombres de las 12 características de cada subconjunto."""
    return dict(_RES['pipeline'])


def roc_prueba(condicion):
    """Predicciones reales del MLP en el conjunto de prueba de masas (Fig. 6.3.2), condicion 'C1' o 'C4'.
    'label' (0 benigna, 1 maligna) y 'prob' (probabilidad de maligno que da el MLP), una por lesión;
    'fpr', 'tpr' y 'umbral': la curva ROC completa de sklearn (fpr = 1 - especificidad, tpr = sensibilidad);
    'auc', 'ic95', 'n_lesiones', 'n_malignas', 'n_benignas'. El AUC está comprobado contra 7_test.csv."""
    d = np.load(_DIR / 'roc_prueba_masas.npz')
    r = json.load(open(_DIR / 'roc_prueba_masas.json', encoding='utf-8'))[condicion]
    r.update({k: d[f'{condicion}_{k}'] for k in ('label', 'prob', 'fpr', 'tpr', 'umbral')})
    return r


# --- Esfera de Bloch (clips «entrelazar», «lectura_proyectada» y «lectura_z»). Los genera preparar_datos_bloch.py,
# --- que comprueba cada resultado contra X13 y contra los embeddings del M5.

def _bloch():
    return np.load(_DIR / 'bloch.npz'), json.load(open(_DIR / 'bloch.json', encoding='utf-8'))


def bloch_entrelazar(mapa):
    """Qubit 1 (característica x_01) de las 200 lesiones de masas del M6 mientras se aplican sus 11 acoplamientos ZZ.
    mapa: 'C4' (giro en Z) o 'C5' (giro en Y).
    'continua': array (200, 111, 3) con el vector de Bloch (x, y, z): el punto 0 es el estado tras la capa de un qubit
      (estado producto, longitud 1) y cada acoplamiento ocupa 10 puntos consecutivos de su trayectoria real.
    'pasos': array (200, 12, 3), solo los 12 momentos enteros (antes de acoplar y tras cada acoplamiento).
    'longitud_media': lista de 12 longitudes medias del vector en esos momentos (1.0 → 0.054 en C4, → 0.693 en C5).
    'etiquetas': array (200,) con 0 = benigna y 1 = maligna. 'fracciones': puntos por acoplamiento (10)."""
    d, j = _bloch()
    k = 'c4' if mapa == 'C4' else 'c5'
    return {'continua': d[f'entrelazar_{k}_continua'], 'pasos': d[f'entrelazar_{k}'],
            'longitud_media': j[f'longitud_media_{k}'], 'etiquetas': d['etiquetas'],
            'fracciones': j['fracciones_por_compuerta']}


def bloch_lectura():
    """Datos de las lecturas del estado de C4 (mapa completo, sin la capa fija) y de la capa fija.
    'nube12': array (200, 12, 3), vector de Bloch de los 12 qubits de las 200 lesiones (casi todos cerca del centro).
    'indice_a', 'indice_b': índices en la nube de una lesión benigna (A) y una maligna (B) típicas
      (su longitud media de flecha está en la mediana); 'ra', 'rb': sus 12 vectores (12, 3).
    'd2_qubit' (12,) y 'd2_total': distancia al cuadrado entre A y B, qubit por qubit y sumada: es lo que compara
      el kernel proyectado (kernel gaussiano sobre los 36 números).
    'capa_continua': array (200, 131, 3), qubit 1 durante la capa fija: cada compuerta que lo toca y cada CNOT ocupa
      10 puntos de su trayectoria real; el punto final tiene z = <Z_1> del embedding de C4.
    'capa_pasos': (200, 14, 3), solo los momentos enteros. 'etiquetas': (200,).
    'z1_a': <Z_1> exacto de la lesión A; 'p0_a': probabilidad de medir |0> = (1 + z1_a) / 2.
    'disparos': array (1024,) con 1 = salió |0> y 0 = salió |1> (semilla 42); 'disparos_ceros': cuántos |0>;
    'z1_estimado': (ceros - unos) / 1024. 'z12_a': los 12 <Z_i> de la lesión A (lo que recibe el clasificador).
    'z1_media_benignas', 'z1_media_malignas', 'z1_std_benignas', 'z1_std_malignas': resumen de <Z_1> en la nube.
    'capa_compuertas': lista de 13 nombres, la compuerta de cada tramo de 'capa_continua' en orden ('ry' o 'cx');
      el tramo m ocupa los puntos 1 + 10·m … 10·(m + 1)."""
    d, j = _bloch()
    return {'nube12': d['nube12_c4'], 'indice_a': j['indice_a'], 'indice_b': j['indice_b'],
            'ra': d['lectura_ra'], 'rb': d['lectura_rb'], 'd2_qubit': d['lectura_d2_qubit'],
            'd2_total': j['lectura_d2_total'], 'capa_continua': d['capa_nube_continua'],
            'capa_pasos': d['capa_nube'], 'etiquetas': d['etiquetas'], 'z1_a': j['z1_a'], 'p0_a': j['p0_a'],
            'disparos': d['disparos'], 'disparos_ceros': j['disparos_ceros'], 'z1_estimado': j['z1_estimado'],
            'z12_a': d['z12_a'], 'z1_media_benignas': j['z1_nube_media_benignas'],
            'z1_media_malignas': j['z1_nube_media_malignas'], 'z1_std_benignas': j['z1_nube_std_benignas'],
            'z1_std_malignas': j['z1_nube_std_malignas'], 'capa_compuertas': j['capa_etiquetas'][1:]}
