# Mide los tiempos del guion de la presentación y genera su PDF.
#
# Uso, desde la raíz del repositorio:
#   /opt/anaconda3/bin/python Other/defensa/guion.py
#
# - Cuenta las palabras que se dicen en cada diapositiva (las líneas «>» de cada «### N · Título») a 130 palabras
#   por minuto, sin contar las marcas [CLIC] y [▶ VIDEO] ni las acotaciones *( … )*.
# - Lo que sigue a ✂ hasta el final de la línea es omitible: se suma aparte.
# - Reescribe en guion_presentacion.md el tiempo y el acumulado de cada encabezado, los puntos de control y los
#   totales de la introducción y de «Si se va tarde». Se puede correr las veces que haga falta.
# - Convierte el Markdown a HTML con pandoc y lo imprime a PDF con Chrome sin cabeceras: guion_presentacion.pdf.
import re
import subprocess
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
MD = RAIZ / 'guion_presentacion.md'
PDF = RAIZ / 'guion_presentacion.pdf'
# Cualquier navegador Chromium sirve para imprimir; se usa el primero que exista
NAVEGADORES = ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
               '/Applications/Brave Browser.app/Contents/MacOS/Brave Browser']
CHROME = next((n for n in NAVEGADORES if Path(n).exists()), NAVEGADORES[0])
PPM = 130

CSS = """
body{font-family:-apple-system,'Helvetica Neue',Arial,sans-serif;font-size:10.5pt;line-height:1.45;color:#111;
max-width:none;margin:0}
h1{font-size:17pt;margin:0 0 .4em}
h2{font-size:13pt;margin:1.4em 0 .4em;border-bottom:1px solid #ccc;padding-bottom:.2em}
h3{font-size:11pt;margin:1.1em 0 .3em;break-after:avoid}
blockquote{margin:.3em 0 .6em;padding:.35em .8em;border-left:3px solid #2D4DF2;background:#F3F4FB}
blockquote p{margin:.25em 0}
table{border-collapse:collapse;font-size:9pt;width:100%}
th,td{border:1px solid #ccc;padding:3px 5px;vertical-align:top}
th{background:#F3F4FB}
code{font-size:9pt}
hr{border:0;border-top:1px solid #ccc;margin:1.2em 0}
@page{size:A4;margin:16mm 15mm}
"""


def mmss(seg):
    seg = int(5 * round(seg / 5))
    return f'{seg // 60}:{seg % 60:02d}'


def palabras(texto):
    texto = re.sub(r'\*\*\[(CLIC|▶ VIDEO)\]\*\*', ' ', texto)
    texto = re.sub(r'\*\([^)]*\)\*', ' ', texto)
    return len(re.findall(r'[0-9A-Za-zÁÉÍÓÚÜÑáéíóúüñαθπ²√]+(?:[.,][0-9]+)*', texto))


def medir(lineas):
    """Devuelve, por diapositiva, (índice de su encabezado, segundos totales, segundos omitibles)."""
    diapos = []
    actual = None
    for i, linea in enumerate(lineas):
        if re.match(r'^### \d+ · ', linea):
            actual = [i, 0.0, 0.0]
            diapos.append(actual)
        elif re.match(r'^(## |---|\*\*Punto de control)', linea):
            actual = None
        elif actual is not None and linea.startswith('>'):
            texto = linea[1:]
            omitible = texto.split('✂', 1)[1] if '✂' in texto else ''
            actual[1] += palabras(texto) * 60 / PPM
            actual[2] += palabras(omitible) * 60 / PPM
    return diapos


def actualizar():
    lineas = MD.read_text(encoding='utf-8').split('\n')
    diapos = medir(lineas)
    acumulado = 0.0
    acum_en = {}
    for i, seg, _ in diapos:
        acumulado += seg
        base = re.sub(r' · \d+:\d\d \(\d+:\d\d\)$', '', lineas[i])
        lineas[i] = f'{base} · {mmss(seg)} ({mmss(acumulado)})'
        acum_en[i] = acumulado
    total = acumulado
    tijera = sum(o for _, _, o in diapos)
    ultimo = 0.0
    for i, linea in enumerate(lineas):                # cada punto de control lleva el acumulado de la diapositiva previa
        if i in acum_en:
            ultimo = acum_en[i]
        if linea.startswith('**Punto de control'):
            lineas[i] = f'**Punto de control: {mmss(ultimo)}.**'
    s = '\n'.join(lineas)
    s = re.sub(r'Con todo el texto son [^;]+; sin las frases ✂, unos [^.]+\.',
               f'Con todo el texto son {mmss(total)}; sin las frases ✂, unos {mmss(total - tijera)}.', s)
    s = re.sub(r'\(unos [^)]* en total\)', f'(unos {round(tijera)} s en total)', s)
    MD.write_text(s, encoding='utf-8')
    print(f'{len(diapos)} diapositivas · total {mmss(total)} · sin ✂ {mmss(total - tijera)} · ✂ {round(tijera)} s')
    for i, seg, o in diapos:
        print(f'  {lineas[i][4:]}' + (f'  [✂ {round(o)} s]' if o else ''))


def pdf():
    with tempfile.TemporaryDirectory() as tmp:
        css = Path(tmp) / 'guion.css'
        css.write_text(CSS, encoding='utf-8')
        html = Path(tmp) / 'guion.html'
        subprocess.run(['pandoc', str(MD), '-f', 'gfm', '-t', 'html5', '-s', '--embed-resources',
                        '--metadata', 'title=Guion de la presentación · TT 2026-B039', '--css', str(css),
                        '-o', str(html)], check=True)
        # pandoc repite el título como <h1> de cabecera; el Markdown ya trae el suyo
        h = html.read_text(encoding='utf-8')
        h = re.sub(r'<header id="title-block-header">.*?</header>', '', h, flags=re.S)
        html.write_text(h, encoding='utf-8')
        subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                        f'--print-to-pdf={PDF}', html.as_uri()], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print('PDF:', PDF.relative_to(RAIZ.parents[1]))


if __name__ == '__main__':
    actualizar()
    pdf()
