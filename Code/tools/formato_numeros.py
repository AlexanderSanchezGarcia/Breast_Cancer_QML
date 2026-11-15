"""Unifica el formato de números y referencias del reporte (observaciones A1, A2, A5–A7 del Dr. Yaljá).

Reglas (nov. 2026):
  A1  miles con coma:            3\\,568  ->  3{,}568   (texto y modo matemático)
  A2  porcentaje sin espacio:    74\\,\\%  ->  74\\%     (también 74~\\% y 74 \\%)
  A5/A6  Tabla y Figura con mayúscula delante de \\ref: figura~\\ref -> Figura~\\ref, tabla~\\ref -> Tabla~\\ref,
         cuadro~\\ref -> Tabla~\\ref
  A7  "máquina(s) de vectores de soporte" -> "máquina(s) de soporte vectorial"
El punto decimal (A3) no se toca aquí: lo resuelve la opción es-nodecimaldot de babel.

Uso:  python Code/tools/formato_numeros.py [--aplicar] archivo_o_carpeta ...
Sin --aplicar solo cuenta. Ignora _build/, borrador_completo.tex y las bibliografías.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

REGLAS = [
    ("A1 miles", re.compile(r"(?<![\d.])(\d{1,3})((?:\\,\d{3})+)(?![\d])"),
     lambda m: m.group(1) + m.group(2).replace("\\,", "{,}")),
    ("A2 porcentaje", re.compile(r"(\d)(?:\\,|~|\\ | )\\%"), lambda m: m.group(1) + "\\%"),
    ("A6 figura", re.compile(r"\bfigura(s?)(~|\s)(\\ref|\\eqref)"), lambda m: f"Figura{m.group(1)}{m.group(2)}{m.group(3)}"),
    ("A5 tabla", re.compile(r"\btabla(s?)(~|\s)(\\ref)"), lambda m: f"Tabla{m.group(1)}{m.group(2)}{m.group(3)}"),
    ("A5 cuadro", re.compile(r"\b[Cc]uadro(s?)(~|\s)(\\ref)"), lambda m: f"Tabla{m.group(1)}{m.group(2)}{m.group(3)}"),
    ("A7 SVM", re.compile(r"\b([Mm])áquina(s?) de vectores de soporte"),
     lambda m: f"{m.group(1)}áquina{m.group(2)} de soporte vectorial"),
]


def archivos(rutas: list[str]) -> list[Path]:
    out = []
    for r in rutas:
        p = Path(r)
        cand = sorted(p.rglob("*.tex")) if p.is_dir() else [p]
        for f in cand:
            s = str(f)
            if "_build" in s or "borrador_completo" in s or "bibliografia" in f.name:
                continue
            out.append(f)
    return out


def procesar(texto: str) -> tuple[str, dict[str, int]]:
    cuenta = {}
    lineas = texto.split("\n")
    for i, linea in enumerate(lineas):
        if linea.lstrip().startswith("%"):
            continue                                   # los comentarios no se imprimen
        # no tocar rutas, URLs ni código literal
        protegidos = re.findall(r"\\(?:url|href|texttt|verb)\{[^}]*\}|\\input\{[^}]*\}|\\includegraphics(?:\[[^\]]*\])?\{[^}]*\}", linea)
        tmp = linea
        for j, pr in enumerate(protegidos):
            tmp = tmp.replace(pr, f"\x00{j}\x00", 1)
        for nombre, patron, reemplazo in REGLAS:
            tmp, n = patron.subn(reemplazo, tmp)
            cuenta[nombre] = cuenta.get(nombre, 0) + n
        for j, pr in enumerate(protegidos):
            tmp = tmp.replace(f"\x00{j}\x00", pr, 1)
        lineas[i] = tmp
    return "\n".join(lineas), cuenta


ENTERO = re.compile(r"(?<![\d.,{}\\_/A-Za-z-])(\d{1,3})(\d{3})(?![\d.,}])")


def formatear_tabla(texto: str) -> str:
    """Para las tablas generadas: las reglas generales más la coma de miles en enteros >= 1,000 de las filas
    (líneas con &), salvo años 1900-2099 y lo que esté en \\texttt."""
    texto, _ = procesar(texto)
    out = []
    for linea in texto.split("\n"):
        if "&" in linea and not linea.lstrip().startswith("%"):
            partes = re.split(r"(\\texttt\{[^}]*\})", linea)
            for k in range(0, len(partes), 2):
                partes[k] = ENTERO.sub(lambda m: m.group(0) if 1900 <= int(m.group(0)) <= 2099 and len(m.group(0)) == 4
                                       else f"{m.group(1)}{{,}}{m.group(2)}", partes[k])
            linea = "".join(partes)
        out.append(linea)
    return "\n".join(out)


def main() -> None:
    aplicar = "--aplicar" in sys.argv
    rutas = [a for a in sys.argv[1:] if a != "--aplicar"]
    total: dict[str, int] = {}
    for f in archivos(rutas):
        texto = f.read_text(encoding="utf-8")
        nuevo, cuenta = procesar(texto)
        for k, v in cuenta.items():
            total[k] = total.get(k, 0) + v
        if aplicar and nuevo != texto:
            f.write_text(nuevo, encoding="utf-8")
    for k, v in total.items():
        print(f"{k:15s} {v}")
    print("aplicado" if aplicar else "solo conteo (usa --aplicar)")


if __name__ == "__main__":
    main()
