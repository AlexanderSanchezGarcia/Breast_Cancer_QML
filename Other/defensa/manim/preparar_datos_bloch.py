# Datos reales para los clips «entrelazar» y «lectura_bloch» (esfera de Bloch). Correr con el entorno qml_cancer:
#   /opt/anaconda3/envs/qml_cancer/bin/python Other/defensa/manim/preparar_datos_bloch.py
# Escribe datos/bloch.npz y datos/bloch.json. Cada resultado se comprueba contra lo ya calculado en el trabajo:
# X13 (vectores de Bloch del mapa y del circuito completo) y M5 (embeddings <Z_i>).
#
# Física que usa (y que comprueba numéricamente):
# - El vector de Bloch del qubit k es r_k = (<X_k>, <Y_k>, <Z_k>); su estado reducido es rho_k = (I + r_k . sigma) / 2.
# - En el mapa ZZ todas las compuertas de dos qubits son diagonales y conmutan. Las que no tocan al qubit 1 actúan
#   solo sobre los demás qubits y no cambian rho_1. Por eso, añadir uno a uno los 11 acoplamientos (1, j) da la
#   trayectoria exacta de rho_1 desde la capa de un qubit (estado producto, sobre la superficie) hasta el mapa completo.
# - El kernel proyectado del trabajo (X6) es un kernel gaussiano sobre los 36 números r_k de los 12 qubits:
#   la distancia que usa es d^2 = sum_k |r_k(A) - r_k(B)|^2 (y ||rho_k - rho_k'||_F^2 = |r_k - r_k'|^2 / 2).
# - Medir Z_1 después de la capa fija da <Z_1> = componente z del vector de Bloch tras la capa; con disparos, cada
#   medición da |0> con probabilidad (1 + <Z_1>) / 2.
import json
from pathlib import Path

import numpy as np
import pandas as pd
from qiskit import QuantumCircuit
from qiskit.circuit.library import pauli_feature_map, real_amplitudes, zz_feature_map
from qiskit.quantum_info import Statevector, partial_trace

ROOT = Path('/Users/alexander_san/TT')
SALIDA = Path(__file__).resolve().parent / 'datos'
N = 12
COLS = [f'x_{i:02d}' for i in range(1, 13)]
PAULI = {'X': np.array([[0, 1], [1, 0]], complex), 'Y': np.array([[0, -1j], [1j, 0]]), 'Z': np.diag([1.0, -1.0]).astype(complex)}

x = pd.read_parquet(ROOT / 'Data/processed/m4/x_mass.parquet').set_index('case_id')
sub = pd.read_csv(ROOT / 'Data/processed/m5/submuestra_mass.csv')
X = x.loc[sub.case_id, COLS].to_numpy(float)
y = sub.label.to_numpy(int)
res = json.load(open(SALIDA / 'resumen.json', encoding='utf-8'))
# Pareja típica para la lectura: la benigna y la maligna de la submuestra cuya longitud media de flecha
# (promedio sobre los 12 qubits, mapa de C4, X13) está más cerca de la mediana. Una pareja atípica confundiría:
# si una característica vale casi pi, el acoplamiento (pi - x_i)(pi - x_j) casi desaparece y ese qubit casi no se entrelaza.
_b = pd.read_csv(ROOT / 'Code/results/X13_bloch_puntos.csv')
_m = _b[(_b.finding_type == 'mass') & (_b.state == 'F4')].groupby(['case_id', 'label']).length.mean().reset_index()
_med = _m.length.median()
_m['dist'] = (_m.length - _med).abs()
caso_a = _m[_m.label == 0].sort_values(['dist', 'case_id']).case_id.iloc[0]
caso_b = _m[_m.label == 1].sort_values(['dist', 'case_id']).case_id.iloc[0]


def bloch(sv, k):
    """Vector de Bloch del qubit k (índice de Qiskit) del estado sv."""
    rho = partial_trace(sv, [q for q in range(N) if q != k]).data
    return np.array([np.real(np.trace(rho @ PAULI[p])) for p in 'XYZ'])


def primera_capa(xv, eje):
    qc = QuantumCircuit(N)
    qc.h(range(N))
    for i in range(N):
        if eje == 'Z':
            qc.p(2 * xv[i], i)
        else:
            qc.ry(2 * xv[i], i)
    return qc


SUB = 10   # fracciones por compuerta: la trayectoria entre compuertas es la que de verdad recorre el estado


def trayectoria_entrelazar(xv, eje, sub=1):
    """r_1 tras la capa de un qubit y durante cada acoplamiento ZZ (1, j), j = 2..12. Con sub > 1, cada acoplamiento
    se aplica en sub fracciones de su fase (RZZ(t·phi), t = 1/sub, ..., 1): 1 + 11·sub puntos."""
    sv = Statevector(primera_capa(xv, eje))
    pts = [bloch(sv, 0)]
    for j in range(1, N):
        phi = 2 * (np.pi - xv[0]) * (np.pi - xv[j])
        for t in range(1, sub + 1):
            qc = QuantumCircuit(N)
            qc.rzz(phi * t / sub, 0, j)
            pts.append(bloch(sv.evolve(qc), 0))
        qc = QuantumCircuit(N)
        qc.rzz(phi, 0, j)
        sv = sv.evolve(qc)
    return np.array(pts)


# 1. Entrelazar: trayectorias del qubit 1 para las 200 lesiones de masas del M6, en C4 y C5
tray = {e: np.array([trayectoria_entrelazar(r, e) for r in X]) for e in ('Z', 'Y')}   # (200, 12, 3)
tray_cont = {e: np.array([trayectoria_entrelazar(r, e, SUB) for r in X]) for e in ('Z', 'Y')}   # (200, 111, 3)
for e in ('Z', 'Y'):
    assert np.abs(tray_cont[e][:, ::SUB] - tray[e]).max() < 1e-12   # los puntos enteros coinciden

# Comprobación: el último punto (todos los acoplamientos del qubit 1) es el vector de Bloch del mapa completo de X13
b13 = pd.read_csv(ROOT / 'Code/results/X13_bloch_puntos.csv')
for e, st in (('Z', 'F4'), ('Y', 'F5')):
    ref = b13[(b13.finding_type == 'mass') & (b13.state == st) & (b13.qubit == 1)].set_index('case_id').loc[sub.case_id, ['rx', 'ry', 'rz']].to_numpy()
    err = np.abs(tray[e][:, -1] - ref).max()
    assert err < 1e-10, (st, err)
    print(f'entrelazar {st}: último punto = X13 (error {err:.1e})')
# y el primer punto está sobre la superficie (estado producto)
assert np.allclose(np.linalg.norm(tray['Z'][:, 0], axis=1), 1) and np.allclose(np.linalg.norm(tray['Y'][:, 0], axis=1), 1)

# 2. Lectura: los 12 vectores de Bloch de las lesiones A (benigna) y B (maligna) tras el mapa de C4
fm4 = zz_feature_map(N, reps=1)
asignar = lambda fm, v: fm.assign_parameters(dict(zip(fm.parameters, v)))
sa, sb = (Statevector(asignar(fm4, x.loc[c, COLS].to_numpy(float))) for c in (caso_a, caso_b))
ra = np.array([bloch(sa, k) for k in range(N)])
rb = np.array([bloch(sb, k) for k in range(N)])
for c, r in ((caso_a, ra), (caso_b, rb)):
    ref = b13[(b13.finding_type == 'mass') & (b13.state == 'F4') & (b13.case_id == c)].sort_values('qubit')[['rx', 'ry', 'rz']].to_numpy()
    if len(ref) == N:
        assert np.abs(r - ref).max() < 1e-10
d2_qubit = ((ra - rb) ** 2).sum(axis=1)
nube12 = np.stack([b13[(b13.finding_type == 'mass') & (b13.state == 'F4') & (b13.qubit == k)].set_index('case_id').loc[sub.case_id, ['rx', 'ry', 'rz']].to_numpy() for k in range(1, 13)], axis=1)   # (200, 12, 3)
idx_a, idx_b = int(np.where(sub.case_id == caso_a)[0][0]), int(np.where(sub.case_id == caso_b)[0][0])
assert np.abs(nube12[idx_a] - ra).max() < 1e-10 and np.abs(nube12[idx_b] - rb).max() < 1e-10
fidelidad = float(abs(sa.inner(sb)) ** 2)

# 3. Capa fija: recorrido del qubit 1 de la lesión A, compuerta por compuerta, y su <Z_1>
ansatz = real_amplitudes(N, reps=1)
theta = np.random.default_rng(42).uniform(0, 2 * np.pi, ansatz.num_parameters)
capa = ansatz.assign_parameters(dict(zip(ansatz.parameters, theta))).decompose()
qc = asignar(fm4, x.loc[caso_a, COLS].to_numpy(float))
sv = Statevector(qc)
recorrido, etiquetas = [bloch(sv, 0)], ['tras el mapa']
for ins in capa.data:
    sv = sv.evolve(ins.operation, [capa.find_bit(q).index for q in ins.qubits])
    # un punto por compuerta que toca al qubit 1 o por cada CNOT de la cadena
    if ins.operation.name == 'cx' or 0 in [capa.find_bit(q).index for q in ins.qubits]:
        recorrido.append(bloch(sv, 0))
        etiquetas.append(ins.operation.name)
recorrido = np.array(recorrido)
emb = pd.read_parquet(ROOT / 'Data/processed/m5/emb_mass.parquet').set_index('case_id')
z1 = float(emb.loc[caso_a, 'C4_01'])
assert abs(recorrido[-1, 2] - z1) < 1e-10, (recorrido[-1, 2], z1)
z12_a = emb.loc[caso_a, [f'C4_{i:02d}' for i in range(1, 13)]].to_numpy(float)

# 3b. Capa fija para las 200 lesiones: vector de Bloch del qubit 1 en los mismos 14 momentos, y su <Z_1> final
from qiskit.quantum_info import Operator
from scipy.linalg import fractional_matrix_power


def recorrido_capa(xv, sub=1):
    """Qubit 1 durante la capa fija. Cada compuerta que toca al qubit 1 y cada CNOT se aplica en sub fracciones
    (R_Y(t·theta) y CNOT^t, un camino unitario válido); las demás compuertas se aplican de una vez."""
    sv = Statevector(asignar(fm4, xv))
    pts = [bloch(sv, 0)]
    for ins in capa.data:
        qs = [capa.find_bit(q).index for q in ins.qubits]
        if ins.operation.name == 'cx' or 0 in qs:
            U = Operator(ins.operation).data
            for t in range(1, sub + 1):
                Ut = fractional_matrix_power(U, t / sub) if t < sub else U
                pts.append(bloch(sv.evolve(Operator(Ut), qs), 0))
        sv = sv.evolve(ins.operation, qs)
    return np.array(pts)
z1_nube = emb.loc[sub.case_id, 'C4_01'].to_numpy(float)
capa_nube = np.array([recorrido_capa(r) for r in X])          # (200, 14, 3)
capa_nube_cont = np.array([recorrido_capa(r, SUB) for r in X])   # (200, 131, 3)
assert np.abs(capa_nube_cont[:, ::SUB] - capa_nube).max() < 1e-10
assert np.abs(capa_nube[:, -1, 2] - z1_nube).max() < 1e-10
assert np.abs(capa_nube[:, 0] - tray['Z'][:, -1]).max() < 1e-10   # empieza donde termina «entrelazar» (C4)
print('capa: nube de 200 comprobada contra C4_01 del M5')

# 4. Disparos: 1,024 mediciones de Z_1 para la lesión A, con semilla
rng = np.random.default_rng(42)
p0 = (1 + z1) / 2
muestras = rng.random(1024) < p0      # True = |0>
ceros = int(muestras.sum())

np.savez_compressed(SALIDA / 'bloch.npz',
                    entrelazar_c4=tray['Z'], entrelazar_c5=tray['Y'], entrelazar_c4_continua=tray_cont['Z'], entrelazar_c5_continua=tray_cont['Y'], nube12_c4=nube12, etiquetas=y,
                    lectura_ra=ra, lectura_rb=rb, lectura_d2_qubit=d2_qubit,
                    capa_recorrido=recorrido, capa_nube=capa_nube, capa_nube_continua=capa_nube_cont, disparos=muestras.astype(np.int8), z12_a=z12_a)
json.dump({
    'caso_a': caso_a, 'caso_b': caso_b, 'indice_a': idx_a, 'indice_b': idx_b, 'fracciones_por_compuerta': SUB,
    'etiqueta_a': int(x.loc[caso_a, 'label']), 'etiqueta_b': int(x.loc[caso_b, 'label']),
    'longitud_media_c4': [float(v) for v in np.linalg.norm(tray['Z'], axis=2).mean(axis=0)],
    'longitud_media_c5': [float(v) for v in np.linalg.norm(tray['Y'], axis=2).mean(axis=0)],
    'lectura_d2_total': float(d2_qubit.sum()),
    'longitud_media_mediana_f4': float(_med),
    'lectura_longitud_a': [float(v) for v in np.linalg.norm(ra, axis=1)],
    'lectura_longitud_b': [float(v) for v in np.linalg.norm(rb, axis=1)],
    'fidelidad_ab': fidelidad,
    'capa_etiquetas': etiquetas,
    'z1_nube_std_benignas': float(z1_nube[y == 0].std()), 'z1_nube_std_malignas': float(z1_nube[y == 1].std()),
    'z1_nube_media_benignas': float(z1_nube[y == 0].mean()), 'z1_nube_media_malignas': float(z1_nube[y == 1].mean()),
    'z1_a': z1, 'p0_a': p0, 'disparos_ceros': ceros, 'disparos_total': 1024,
    'z1_estimado': (2 * ceros - 1024) / 1024,
}, open(SALIDA / 'bloch.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('longitud media del qubit 1, C4, paso a paso:', np.round(np.linalg.norm(tray['Z'], axis=2).mean(axis=0), 3))
print('longitud media del qubit 1, C5, paso a paso:', np.round(np.linalg.norm(tray['Y'], axis=2).mean(axis=0), 3))
print('A', caso_a, 'label', int(x.loc[caso_a, 'label']), '| B', caso_b, 'label', int(x.loc[caso_b, 'label']))
print('d2 por qubit:', np.round(d2_qubit, 4), 'total', round(float(d2_qubit.sum()), 4), '| fidelidad', fidelidad)
print('capa: puntos', len(recorrido), 'z1 final', z1, '| disparos: ceros', ceros, 'z estimado', (2 * ceros - 1024) / 1024)
