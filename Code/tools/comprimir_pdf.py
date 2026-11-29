"""Reduce el peso de un PDF re-codificando solo sus imagenes.

- Texto, fuentes, enlaces y marcadores quedan intactos.
- Cada imagen se re-muestrea a DPI segun su tamano impreso.
- Graficas -> paleta indexada de 256 colores + Flate (como pngquant), si el error es bajo.
- Fotos (mamografias) -> JPEG calidad Q, sin submuestreo de color.
- Uso: python comprimir_pdf.py entrada.pdf salida.pdf [dpi] [calidad] [--dry]
"""
import io
import math
import sys
import zlib

import fitz
from PIL import Image, ImageChops, ImageStat

args = [a for a in sys.argv[1:] if not a.startswith("--")]
src, dst = args[0], args[1]
DPI = float(args[2]) if len(args) > 2 else 300
Q = int(args[3]) if len(args) > 3 else 90
DRY = "--dry" in sys.argv
MIN_PSNR = 38.0     # dB; por debajo, la paleta se descarta
MIN_BYTES = 40_000  # imagenes mas chicas no se tocan (logos, iconos)

doc = fitz.open(src)

info = {}
for page in doc:
    for img in page.get_images(full=True):
        xref, smask = img[0], img[1]
        for r in page.get_image_rects(xref):
            d = info.setdefault(xref, dict(smask=smask, win=0, page=page.number))
            if r.width / 72 > d["win"]:
                d.update(win=r.width / 72, page=page.number)


def load(xref, smask):
    pix = fitz.Pixmap(doc, xref)
    if smask:
        pix = fitz.Pixmap(pix, fitz.Pixmap(doc, smask))
    if pix.colorspace and pix.colorspace.n not in (1, 3):
        pix = fitz.Pixmap(fitz.csRGB, pix)
    mode = {1: "L", 2: "LA", 3: "RGB", 4: "RGBA"}[pix.n]
    im = Image.frombytes(mode, (pix.width, pix.height), pix.samples)
    if im.mode in ("RGBA", "LA"):  # componer sobre blanco (la pagina es blanca)
        bg = Image.new(im.mode[:-1], im.size, 255)
        bg.paste(im, mask=im.getchannel("A"))
        im = bg
    return im


def psnr(a, b):
    mse = sum(v ** 2 for v in ImageStat.Stat(ImageChops.difference(a, b)).rms) / len(a.getbands())
    return 99.0 if mse == 0 else 10 * math.log10(255 ** 2 / mse)


tot_old = tot_new = 0
plan = []
for xref, d in sorted(info.items()):
    sm = d["smask"]
    old = len(doc.xref_stream_raw(xref)) + (len(doc.xref_stream_raw(sm)) if sm else 0)
    if d["win"] <= 0 or old < MIN_BYTES:
        continue
    im = load(xref, sm)
    dpi0 = im.width / d["win"]
    if dpi0 > DPI * 1.05:
        nw = round(d["win"] * DPI)
        im = im.resize((nw, round(im.height * nw / im.width)), Image.LANCZOS)

    cands = {}
    # Flate sin perdida (referencia)
    cands["flate"] = (zlib.compress(im.tobytes(), 9), im.mode, None, 99.0)
    # Paleta de 256 colores
    if im.mode == "RGB":
        q = im.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
        p = psnr(im, q.convert("RGB"))
        if p >= MIN_PSNR:
            pal = q.getpalette()[: 3 * 256]
            pal += [0] * (3 * 256 - len(pal))
            cands["paleta"] = (zlib.compress(q.tobytes(), 9), "P", bytes(pal), p)
    # JPEG
    b = io.BytesIO()
    im.save(b, "JPEG", quality=Q, subsampling=0, optimize=True)
    pj = psnr(im, Image.open(io.BytesIO(b.getvalue())).convert(im.mode))
    cands["jpeg"] = (b.getvalue(), im.mode, None, pj)

    # Regla: JPEG solo si es fotografica (JPEG < 60 % de la mejor opcion sin perdida/paleta)
    best_lossless = min((k for k in ("paleta", "flate") if k in cands), key=lambda k: len(cands[k][0]))
    kind = "jpeg" if len(cands["jpeg"][0]) < 0.6 * len(cands[best_lossless][0]) else best_lossless
    data = cands[kind][0]
    if len(data) >= 0.95 * old:
        kind, data = None, None
    tot_old += old
    tot_new += len(data) if data else old
    plan.append((xref, im.size, kind, cands[kind] if kind else None))
    print(f"p{d['page']+1:3d} x{xref:5d} {dpi0:4.0f}->{min(dpi0, DPI):3.0f}dpi "
          f"{(kind or 'igual'):6s} PSNR {cands[kind][3] if kind else 99:5.1f} dB  "
          f"{old/1e6:5.2f} -> {(len(data) if data else old)/1e6:5.2f} MB")

print(f"\nImagenes tocadas: {tot_old/1e6:.2f} MB -> {tot_new/1e6:.2f} MB")
if DRY:
    sys.exit()

for xref, (w, h), kind, cand in plan:
    if not kind:
        continue
    data, mode, pal, _ = cand
    if kind == "jpeg":
        cs, filt = ("/DeviceRGB" if mode == "RGB" else "/DeviceGray"), "/DCTDecode"
    elif kind == "paleta":
        cs, filt = f"[/Indexed /DeviceRGB 255 <{pal.hex()}>]", "/FlateDecode"
    else:
        cs, filt = ("/DeviceRGB" if mode == "RGB" else "/DeviceGray"), "/FlateDecode"
    doc.update_object(xref, f"<< /Type /XObject /Subtype /Image /Width {w} /Height {h} "
                            f"/ColorSpace {cs} /BitsPerComponent 8 >>")
    doc.update_stream(xref, data, new=True, compress=False)
    doc.xref_set_key(xref, "Filter", filt)  # update_stream sin compresion borra /Filter

doc.save(dst, garbage=4, deflate=True, deflate_images=False, use_objstms=1)
print("Guardado", dst)
