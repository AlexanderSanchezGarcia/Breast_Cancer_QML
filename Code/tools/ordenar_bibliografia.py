"""Reordena Docs/bibliografia.tex en orden de primera aparición de cada cita (observación A4 del Dr. Yaljá).

Lee el orden de los \\citation{...} de Docs/Technical_Report.aux (hay que compilar antes) y reescribe el
entorno thebibliography: primero las entradas citadas, en ese orden; después, las no citadas (comentadas),
en su orden original. Cada entrada conserva sus comentarios de cabecera («% --- Referencia N»), que se
renumeran. No cambia el texto de ninguna entrada.

Uso:  python Code/tools/ordenar_bibliografia.py [--aplicar]
Sin --aplicar solo muestra el orden nuevo. Después de aplicar hay que compilar dos veces.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
BIB = RAIZ / "Docs/bibliografia.tex"
AUX = RAIZ / "Docs/Technical_Report.aux"
# Otro documento:  --bib Docs/articulo/articulo.tex --aux Docs/articulo/articulo.aux
for _i, _a in enumerate(sys.argv):
    if _a == "--bib":
        BIB = RAIZ / sys.argv[_i + 1]
    if _a == "--aux":
        AUX = RAIZ / sys.argv[_i + 1]

ITEM = re.compile(r"^\s*(%\s*)?\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}")
CABECERA = re.compile(r"^\s*%\s*---")


def orden_citas() -> list[str]:
    vistos, orden = set(), []
    for m in re.finditer(r"\\citation\{([^}]*)\}", AUX.read_text(encoding="utf-8")):
        for k in m.group(1).split(","):
            k = k.strip()
            if k and k not in vistos:
                vistos.add(k)
                orden.append(k)
    return orden


def partir(lineas: list[str]):
    ini = next(i for i, l in enumerate(lineas) if "\\begin{thebibliography}" in l)
    fin = next(i for i, l in enumerate(lineas) if "\\end{thebibliography}" in l)
    cuerpo = lineas[ini + 1:fin]
    items = [i for i, l in enumerate(cuerpo) if ITEM.match(l)]
    # el inicio de cada entrada sube hasta su cabecera «% ---» si está inmediatamente antes (solo comentarios entre medio)
    starts = []
    for i in items:
        s = i
        j = i - 1
        while j >= 0 and cuerpo[j].strip().startswith("%") and not ITEM.match(cuerpo[j]) and i - j <= 4:
            if CABECERA.match(cuerpo[j]):
                s = j
                break
            j -= 1
        starts.append(s)
    pre = cuerpo[:starts[0]]
    entradas = []
    for n, s in enumerate(starts):
        e = starts[n + 1] if n + 1 < len(starts) else len(cuerpo)
        bloque = cuerpo[s:e]
        m = ITEM.match(cuerpo[items[n]])
        entradas.append({"clave": m.group(2), "comentada": bool(m.group(1)), "lineas": bloque})
    return lineas[:ini + 1], pre, entradas, lineas[fin:]


def main() -> None:
    lineas = BIB.read_text(encoding="utf-8").split("\n")
    cabeza, pre, entradas, cola = partir(lineas)
    citas = orden_citas()
    por_clave = {e["clave"]: e for e in entradas}
    faltan = [k for k in citas if k not in por_clave]
    if faltan:
        sys.exit(f"Citas sin \\bibitem: {faltan}")
    comentadas_citadas = [k for k in citas if por_clave[k]["comentada"]]
    if comentadas_citadas:
        sys.exit(f"Citas cuyo \\bibitem está comentado: {comentadas_citadas}")
    citadas = [por_clave[k] for k in citas]
    resto = [e for e in entradas if e["clave"] not in set(citas)]
    nuevas = citadas + resto
    assert sorted(e["clave"] for e in nuevas) == sorted(e["clave"] for e in entradas)
    salida, n = [], 0
    for e in nuevas:
        bloque = list(e["lineas"])
        for i, l in enumerate(bloque):
            if CABECERA.match(l) and "Referencia" in l:
                n += 1
                bloque[i] = re.sub(r"Referencia\s+\d+", f"Referencia {n}", l, count=1)
                break
        salida += bloque
    texto = "\n".join(cabeza + pre + salida + cola)
    print(f"{len(citadas)} citadas en orden de aparición; {len(resto)} sin citar al final.")
    print("Primeras 5:", [e["clave"] for e in citadas[:5]])
    if "--aplicar" in sys.argv:
        BIB.write_text(texto, encoding="utf-8")
        print("aplicado: compila dos veces")


if __name__ == "__main__":
    main()
