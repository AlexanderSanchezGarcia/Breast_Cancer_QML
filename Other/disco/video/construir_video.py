#!/usr/bin/env python3
"""Construye el video MP4 del Trabajo Terminal desde guion_video.json.

Ejecución recomendada desde la raíz del repositorio:
    python3 Other/disco/video/construir_video.py

Reglas:
- Todo texto y parámetro proviene de Other/disco/video/guion_video.json.
- Solo escribe dentro de Other/disco/video/salida/.
- Genera también subtitulos.srt, tmp/subtitulos.ass y tmp/metadata_escenas.json.
"""

from __future__ import annotations

import concurrent.futures
import json
import math
import os
import re
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image, ImageDraw, ImageFont

# Rutas base (relativas a la raíz del repositorio)
SCRIPT_PATH = Path(__file__).resolve()
VIDEO_DIR = SCRIPT_PATH.parent
REPO_ROOT = SCRIPT_PATH.parents[3]
GUION_PATH = VIDEO_DIR / "guion_video.json"
SALIDA_DIR = VIDEO_DIR / "salida"
TMP_DIR = SALIDA_DIR / "tmp"

OUTPUT_MP4 = SALIDA_DIR / "Video_TT_2026-B039.mp4"
OUTPUT_SRT = SALIDA_DIR / "subtitulos.srt"
OUTPUT_ASS = TMP_DIR / "subtitulos.ass"
METADATA_JSON = TMP_DIR / "metadata_escenas.json"

# Herramientas del sistema
JUPYTER_BIN = "/opt/anaconda3/envs/qml_cancer/bin/jupyter"
BRAVE_BIN = "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser"

# Parámetros visuales y de montaje (no contienen texto ni cifras del guion)
SUBTITLE_BAND_H = 160       # Franja inferior reservada para subtítulos (en imágenes y tarjetas)
SUBTITLE_MAX_CHARS = 60     # Máximo de caracteres por línea
SUBTITLE_FONT_SIZE = 42     # Tamaño ASS en PlayRes 1920x1080
FADE_DUR_S = 0.28           # Fundido suave hacia/desde blanco entre escenas
AUDIO_LEAD_S = 0.12         # Pequeño margen inicial antes de iniciar la voz
AUDIO_SR = 48000            # Frecuencia de muestreo uniforme para concatenación
NOTEBOOK_CSS_W = 1280       # 1280 * 1.5 = 1920 px físicos
NOTEBOOK_CSS_H = 5500       # 5500 * 1.5 = 8250 px físicos (~7.6 pantallas, dentro de 6–8)
NOTEBOOK_SCALE = 1.5
IMAGE_ZOOM_MAX = 1.035      # Acercamiento suave 100 % -> 103.5 %

# Índices de fuente en /System/Library/Fonts/HelveticaNeue.ttc
FONT_IDX_REGULAR = 0
FONT_IDX_BOLD = 1
FONT_IDX_ITALIC = 2
FONT_IDX_LIGHT = 7
FONT_IDX_MEDIUM = 10

DANGLING_WORDS = {
    "a", "al", "cada", "con", "de", "del", "el", "en", "la", "las", "lo", "los",
    "o", "para", "por", "que", "se", "sin", "su", "sus", "un", "una",
    "unas", "unos", "y", "e", "ni",
}


def run_cmd(cmd: list[str], *, check: bool = True, capture: bool = False) -> subprocess.CompletedProcess[str]:
    kwargs: dict[str, Any] = {"check": check, "text": True}
    if capture:
        kwargs["stdout"] = subprocess.PIPE
        kwargs["stderr"] = subprocess.PIPE
    else:
        kwargs["stdout"] = subprocess.DEVNULL
        kwargs["stderr"] = subprocess.PIPE
    try:
        return subprocess.run(cmd, **kwargs)
    except subprocess.CalledProcessError as exc:
        stderr = exc.stderr or ""
        raise RuntimeError(f"Comando falló ({exc.returncode}): {' '.join(cmd)}\n{stderr[-1200:]}") from exc


def ffprobe_json(path: Path) -> dict[str, Any]:
    res = run_cmd(
        ["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)],
        capture=True,
    )
    return json.loads(res.stdout)


def probe_duration(path: Path) -> float:
    info = ffprobe_json(path)
    dur = info.get("format", {}).get("duration")
    if dur is not None:
        return float(dur)
    for stream in info.get("streams", []):
        if "duration" in stream:
            return float(stream["duration"])
    raise RuntimeError(f"No se pudo obtener duración de {path}")


def hex_to_rgb(hex_color: str) -> tuple[int, int, int]:
    h = hex_color.strip().lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def blend_rgb(c1: tuple[int, int, int], c2: tuple[int, int, int], alpha: float) -> tuple[int, int, int]:
    return tuple(int(round(a * (1.0 - alpha) + b * alpha)) for a, b in zip(c1, c2))


def load_font(font_path: str, size: int, index: int = FONT_IDX_REGULAR) -> ImageFont.FreeTypeFont:
    try:
        return ImageFont.truetype(font_path, size=size, index=index)
    except OSError:
        return ImageFont.truetype(font_path, size=size, index=0)


# ---------------------------------------------------------------------------
# Narración (say + WAV normalizado)
# ---------------------------------------------------------------------------

def generate_narration(
    scene_id: str,
    text: str,
    voice: str,
    rate_wpm: int,
    audio_dir: Path,
) -> tuple[Path, float]:
    audio_dir.mkdir(parents=True, exist_ok=True)
    txt_path = audio_dir / f"{scene_id}.txt"
    aiff_path = audio_dir / f"{scene_id}.aiff"
    wav_path = audio_dir / f"{scene_id}.wav"

    txt_path.write_text(text, encoding="utf-8")
    run_cmd(["say", "-v", voice, "-r", str(rate_wpm), "-f", str(txt_path), "-o", str(aiff_path)])
    run_cmd([
        "ffmpeg", "-y", "-v", "error",
        "-i", str(aiff_path),
        "-ar", str(AUDIO_SR), "-ac", "2", "-c:a", "pcm_s16le",
        str(wav_path),
    ])
    dur = probe_duration(wav_path)
    return wav_path, dur


def pad_audio_to_duration(wav_path: Path, out_wav: Path, exact_dur: float, lead_s: float) -> Path:
    delay_ms = int(round(lead_s * 1000))
    run_cmd([
        "ffmpeg", "-y", "-v", "error",
        "-i", str(wav_path),
        "-af", f"adelay={delay_ms}|{delay_ms},apad,atrim=0:{exact_dur:.6f}",
        "-ar", str(AUDIO_SR), "-ac", "2", "-c:a", "pcm_s16le",
        str(out_wav),
    ])
    return out_wav


# ---------------------------------------------------------------------------
# Partición de subtítulos (ASS + SRT) sin modificar ni un solo carácter
# ---------------------------------------------------------------------------

def wrap_two_lines(text: str, max_chars: int = SUBTITLE_MAX_CHARS) -> list[str] | None:
    if len(text) <= max_chars:
        return [text]
    best: tuple[float, list[str]] | None = None
    for i, ch in enumerate(text):
        if ch == " " and i <= max_chars and (len(text) - i - 1) <= max_chars:
            left = text[:i]
            right = text[i + 1 :]
            diff = abs(len(left) - len(right))
            bonus = 0.0
            last_ch = left[-1]
            if last_ch in ".?!":
                bonus = 22.0
            elif last_ch in ":;·":
                bonus = 14.0
            elif last_ch == ",":
                bonus = 9.0
            last_word = left.rsplit(" ", 1)[-1].lower().strip("¿¡«»\"'()")
            penalty = 14.0 if (last_word in DANGLING_WORDS or last_word.isdigit()) else 0.0
            score = diff - bonus + penalty
            if best is None or score < best[0]:
                best = (score, [left, right])
    return best[1] if best is not None else None


def split_subtitle_blocks(text: str, max_chars: int = SUBTITLE_MAX_CHARS) -> list[str]:
    one = wrap_two_lines(text, max_chars)
    if one is not None:
        blocks = ["\n".join(one)]
    else:
        words = text.split(" ")
        n = len(words)
        valid: dict[tuple[int, int], tuple[str, list[str]]] = {}
        for i in range(n):
            for j in range(i + 1, n + 1):
                sub = " ".join(words[i:j])
                if len(sub) > max_chars * 2 + 1:
                    break
                wrapped = wrap_two_lines(sub, max_chars)
                if wrapped is not None:
                    valid[(i, j)] = (sub, wrapped)

        blocks = []
        for k_blocks in range(2, n + 1):
            avg = len(text) / k_blocks
            dp: dict[tuple[int, int], tuple[float, list[str]]] = {(0, 0): (0.0, [])}
            for k in range(1, k_blocks + 1):
                for j in range(k, n + 1):
                    best: tuple[float, list[str]] | None = None
                    for i in range(k - 1, j):
                        if (k - 1, i) not in dp or (i, j) not in valid:
                            continue
                        sub, lines = valid[(i, j)]
                        prev_cost, prev_path = dp[(k - 1, i)]
                        cost = (len(sub) - avg) ** 2
                        if len(sub) < 22:
                            cost += 2500.0
                        if k < k_blocks:
                            end_ch = sub[-1]
                            if end_ch in ".?!":
                                cost -= 2200.0
                            elif end_ch in ":;":
                                cost -= 1400.0
                            elif end_ch == ",":
                                cost -= 800.0
                            last_word = sub.rsplit(" ", 1)[-1].lower().strip("¿¡«»\"'()")
                            if last_word in DANGLING_WORDS or last_word.isdigit():
                                cost += 1800.0
                        tot = prev_cost + cost
                        if best is None or tot < best[0]:
                            best = (tot, prev_path + ["\n".join(lines)])
                    if best is not None:
                        dp[(k, j)] = best
            if (k_blocks, n) in dp:
                blocks = dp[(k_blocks, n)][1]
                break

    if not blocks:
        raise RuntimeError(f"No fue posible partir subtítulo: {text!r}")

    rebuilt = " ".join(b.replace("\n", " ") for b in blocks)
    if rebuilt != text:
        raise AssertionError(f"Pérdida de exactitud en subtítulo:\n  esperado: {text!r}\n  obtenido: {rebuilt!r}")
    return blocks


def fmt_ass_time(sec: float) -> str:
    cs = max(0, int(round(sec * 100)))
    h = cs // 360000
    cs %= 360000
    m = cs // 6000
    cs %= 6000
    s = cs // 100
    cs %= 100
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def fmt_srt_time(sec: float) -> str:
    ms = max(0, int(round(sec * 1000)))
    h = ms // 3600000
    ms %= 3600000
    m = ms // 60000
    ms %= 60000
    s = ms // 1000
    ms %= 1000
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def escape_ass_text(block: str) -> str:
    escaped = block.replace("\\", r"\\").replace("{", r"\{").replace("}", r"\}")
    return escaped.replace("\n", r"\N")


def write_subtitles(
    timeline_entries: list[dict[str, Any]],
    width: int,
    height: int,
    ass_path: Path,
    srt_path: Path,
) -> list[dict[str, Any]]:
    ass_header = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {width}
PlayResY: {height}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Helvetica Neue,{SUBTITLE_FONT_SIZE},&H00FFFFFF,&H000000FF,&H00000000,&H2B000000,0,0,0,0,100,100,0,0,4,0,14,2,80,80,28,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ass_lines: list[str] = [ass_header.rstrip("\n")]
    srt_chunks: list[str] = []
    all_cues: list[dict[str, Any]] = []
    srt_index = 1

    for entry in timeline_entries:
        if entry["omitida"]:
            continue
        blocks = split_subtitle_blocks(entry["subtitulo"], SUBTITLE_MAX_CHARS)
        entry["bloques_subtitulo"] = blocks

        t_start = entry["inicio_s"] + 0.14
        t_end = entry["fin_s"] - 0.14
        if t_end <= t_start:
            t_start = entry["inicio_s"]
            t_end = entry["fin_s"]
        span = t_end - t_start

        weights = [max(1, len(b.replace("\n", " "))) for b in blocks]
        total_w = sum(weights)

        cursor = t_start
        for idx, (block, w) in enumerate(zip(blocks, weights)):
            if idx == len(blocks) - 1:
                b_end = t_end
            else:
                b_end = cursor + span * (w / total_w)

            ass_lines.append(
                f"Dialogue: 0,{fmt_ass_time(cursor)},{fmt_ass_time(b_end)},Default,,0,0,0,,{escape_ass_text(block)}"
            )
            srt_chunks.append(
                f"{srt_index}\n{fmt_srt_time(cursor)} --> {fmt_srt_time(b_end)}\n{block}\n"
            )
            all_cues.append({
                "index": srt_index,
                "scene_id": entry["id"],
                "start_s": round(cursor, 3),
                "end_s": round(b_end, 3),
                "text": block,
            })
            srt_index += 1
            cursor = b_end

    ass_path.write_text("\n".join(ass_lines) + "\n", encoding="utf-8")
    srt_path.write_text("\n".join(srt_chunks), encoding="utf-8")
    return all_cues


# ---------------------------------------------------------------------------
# Tarjetas institucionales (Pillow 2x supersampled)
# ---------------------------------------------------------------------------

def wrap_px(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, max_w: float) -> list[str]:
    if not text:
        return [""]
    words = text.split(" ")
    lines: list[str] = []
    cur = words[0]
    for w in words[1:]:
        cand = f"{cur} {w}"
        if draw.textlength(cand, font=font) <= max_w:
            cur = cand
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def group_non_empty(lines: list[str]) -> list[list[str]]:
    groups: list[list[str]] = []
    cur: list[str] = []
    for ln in lines:
        if ln.strip() == "":
            if cur:
                groups.append(cur)
                cur = []
        else:
            cur.append(ln)
    if cur:
        groups.append(cur)
    return groups


def make_card_base(
    width: int,
    height: int,
    formato: dict[str, Any],
    tarjetas: dict[str, Any],
    scale: int = 2,
) -> tuple[Image.Image, ImageDraw.ImageDraw, int]:
    """Crea el lienzo 2x con fondo, barra superior, logos a color y divisor."""
    w, h = width * scale, height * scale
    bg = hex_to_rgb(formato["fondo"])
    acento = hex_to_rgb(formato["acento"])
    img = Image.new("RGB", (w, h), bg)
    draw = ImageDraw.Draw(img)

    # Barra superior sutil en color acento
    draw.rectangle([0, 0, w, 10 * scale], fill=acento)

    logos = tarjetas.get("logos", {})
    margin_x = 84 * scale
    top_y = 46 * scale
    header_bottom = 204 * scale

    left_logo_rel = logos.get("izquierda")
    if left_logo_rel:
        lp = REPO_ROOT / left_logo_rel
        with Image.open(lp).convert("RGBA") as logo_l:
            target_h = 136 * scale
            target_w = int(round(logo_l.width * (target_h / logo_l.height)))
            logo_l_res = logo_l.resize((target_w, target_h), Image.LANCZOS)
            img.paste(logo_l_res, (margin_x, top_y), logo_l_res)

    right_logo_rel = logos.get("derecha")
    if right_logo_rel:
        rp = REPO_ROOT / right_logo_rel
        with Image.open(rp).convert("RGBA") as logo_r:
            target_h = 122 * scale
            target_w = int(round(logo_r.width * (target_h / logo_r.height)))
            logo_r_res = logo_r.resize((target_w, target_h), Image.LANCZOS)
            img.paste(logo_r_res, (w - margin_x - target_w, top_y + 7 * scale), logo_r_res)

    divider_col = blend_rgb(bg, acento, 0.16)
    draw.rectangle([margin_x, header_bottom, w - margin_x, header_bottom + 2 * scale], fill=divider_col)
    return img, draw, header_bottom + 24 * scale


def render_card_portada(
    out_png: Path,
    width: int,
    height: int,
    formato: dict[str, Any],
    tarjetas: dict[str, Any],
) -> Path:
    s = 2
    img, draw, safe_top = make_card_base(width, height, formato, tarjetas, scale=s)
    w, h = width * s, height * s
    safe_bottom = (height - SUBTITLE_BAND_H - 22) * s

    tinta = hex_to_rgb(formato["tinta"])
    acento = hex_to_rgb(formato["acento"])
    muted = blend_rgb(tinta, hex_to_rgb(formato["fondo"]), 0.25)
    font_path = formato["fuente"]

    groups = group_non_empty(tarjetas["portada"]["lineas"])
    max_text_w = 1520 * s

    # Construir elementos medibles para centrarlos verticalmente
    # Cada ítem: ("text", line, font, color, line_gap) o ("rule", height) o ("space", height)
    items: list[tuple[Any, ...]] = []
    for g_idx, grp in enumerate(groups):
        if g_idx == 0:
            for l_idx, ln in enumerate(grp):
                f = load_font(font_path, (36 if l_idx == 0 else 32) * s, FONT_IDX_MEDIUM if l_idx == 0 else FONT_IDX_REGULAR)
                col = tinta if l_idx == 0 else muted
                for wl in wrap_px(draw, ln, f, max_text_w):
                    items.append(("text", wl, f, col, 14 * s))
            items.append(("space", 34 * s))
            items.append(("rule", 4 * s, 110 * s, acento))
            items.append(("space", 38 * s))
        elif g_idx == 1:
            f = load_font(font_path, 48 * s, FONT_IDX_BOLD)
            for ln in grp:
                for wl in wrap_px(draw, ln, f, max_text_w):
                    items.append(("text", wl, f, tinta, 18 * s))
            items.append(("space", 38 * s))
            items.append(("rule", 4 * s, 110 * s, acento))
            items.append(("space", 34 * s))
        else:
            f = load_font(font_path, 38 * s, FONT_IDX_BOLD)
            for ln in grp:
                for wl in wrap_px(draw, ln, f, max_text_w):
                    items.append(("text", wl, f, acento, 14 * s))
            if g_idx < len(groups) - 1:
                items.append(("space", 24 * s))

    # Medir altura total
    total_h = 0
    measured: list[tuple[int, tuple[Any, ...]]] = []
    for it in items:
        if it[0] == "text":
            _, txt, f, _, gap = it
            bbox = draw.textbbox((0, 0), txt, font=f)
            lh = bbox[3] - bbox[1]
            measured.append((lh + gap, it))
            total_h += lh + gap
        elif it[0] == "rule":
            measured.append((it[1], it))
            total_h += it[1]
        elif it[0] == "space":
            measured.append((it[1], it))
            total_h += it[1]

    y = safe_top + max(0, (safe_bottom - safe_top - total_h) // 2)
    for step_h, it in measured:
        if it[0] == "text":
            _, txt, f, col, _ = it
            bbox = draw.textbbox((0, 0), txt, font=f)
            tw = bbox[2] - bbox[0]
            x = (w - tw) // 2 - bbox[0]
            draw.text((x, y - bbox[1]), txt, font=f, fill=col)
        elif it[0] == "rule":
            _, rh, rw, col = it
            x0 = (w - rw) // 2
            draw.rectangle([x0, y, x0 + rw, y + rh], fill=col)
        y += step_h

    img.resize((width, height), Image.LANCZOS).save(out_png)
    return out_png


def render_card_texto(
    out_png: Path,
    width: int,
    height: int,
    formato: dict[str, Any],
    tarjetas: dict[str, Any],
    titulo: str,
    lineas: list[str],
) -> Path:
    s = 2
    img, draw, safe_top = make_card_base(width, height, formato, tarjetas, scale=s)
    safe_bottom = (height - SUBTITLE_BAND_H - 24) * s

    tinta = hex_to_rgb(formato["tinta"])
    acento = hex_to_rgb(formato["acento"])
    card_bg = blend_rgb(hex_to_rgb(formato["fondo"]), acento, 0.04)
    font_path = formato["fuente"]

    left_x = 120 * s
    right_x = (width - 120) * s
    f_title = load_font(font_path, 54 * s, FONT_IDX_BOLD)
    f_body = load_font(font_path, 34 * s, FONT_IDX_REGULAR)

    # Calcular bloque vertical completo para centrar con elegancia
    title_bbox = draw.textbbox((0, 0), titulo, font=f_title)
    title_h = title_bbox[3] - title_bbox[1]

    pad_x = 34 * s
    pad_y = 24 * s
    bar_w = 7 * s
    max_body_w = (right_x - left_x) - pad_x * 2 - bar_w - 16 * s

    cards_data: list[tuple[list[str], int, list[int]]] = []
    line_gap = 12 * s
    for ln in lineas:
        wrapped = wrap_px(draw, ln, f_body, max_body_w)
        line_hs = []
        for wl in wrapped:
            bb = draw.textbbox((0, 0), wl, font=f_body)
            line_hs.append(bb[3] - bb[1])
        box_h = pad_y * 2 + sum(line_hs) + line_gap * max(0, len(wrapped) - 1)
        cards_data.append((wrapped, box_h, line_hs))

    card_gap = 24 * s
    header_block_h = title_h + 18 * s + 5 * s + 36 * s
    total_h = header_block_h + sum(c[1] for c in cards_data) + card_gap * max(0, len(cards_data) - 1)

    y = safe_top + max(0, (safe_bottom - safe_top - total_h) // 2)

    # Título + barra de acento
    draw.text((left_x - title_bbox[0], y - title_bbox[1]), titulo, font=f_title, fill=acento)
    y += title_h + 18 * s
    draw.rectangle([left_x, y, left_x + 96 * s, y + 5 * s], fill=acento)
    y += 5 * s + 36 * s

    for wrapped, box_h, line_hs in cards_data:
        draw.rounded_rectangle(
            [left_x, y, right_x, y + box_h],
            radius=12 * s,
            fill=card_bg,
        )
        draw.rectangle([left_x, y + 10 * s, left_x + bar_w, y + box_h - 10 * s], fill=acento)
        ty = y + pad_y
        tx = left_x + bar_w + pad_x
        for wl, lh in zip(wrapped, line_hs):
            bb = draw.textbbox((0, 0), wl, font=f_body)
            draw.text((tx - bb[0], ty - bb[1]), wl, font=f_body, fill=tinta)
            ty += lh + line_gap
        y += box_h + card_gap

    img.resize((width, height), Image.LANCZOS).save(out_png)
    return out_png


def render_card_cierre(
    out_png: Path,
    width: int,
    height: int,
    formato: dict[str, Any],
    tarjetas: dict[str, Any],
) -> Path:
    s = 2
    img, draw, safe_top = make_card_base(width, height, formato, tarjetas, scale=s)
    w = width * s
    safe_bottom = (height - SUBTITLE_BAND_H - 22) * s

    tinta = hex_to_rgb(formato["tinta"])
    acento = hex_to_rgb(formato["acento"])
    muted = blend_rgb(tinta, hex_to_rgb(formato["fondo"]), 0.30)
    font_path = formato["fuente"]

    groups = group_non_empty(tarjetas["cierre"]["lineas"])
    max_text_w = 1520 * s

    items: list[tuple[Any, ...]] = []
    n_groups = len(groups)
    for g_idx, grp in enumerate(groups):
        if g_idx == 0:
            f = load_font(font_path, 46 * s, FONT_IDX_BOLD)
            for ln in grp:
                for wl in wrap_px(draw, ln, f, max_text_w):
                    items.append(("text", wl, f, acento, 14 * s))
            items.append(("space", 22 * s))
            items.append(("rule", 4 * s, 110 * s, acento))
            items.append(("space", 34 * s))
        elif g_idx == n_groups - 1:
            f = load_font(font_path, 30 * s, FONT_IDX_REGULAR)
            for ln in grp:
                for wl in wrap_px(draw, ln, f, max_text_w):
                    items.append(("text", wl, f, muted, 12 * s))
        else:
            for l_idx, ln in enumerate(grp):
                is_label = len(grp) > 1 and l_idx == 0
                f = load_font(font_path, (30 if is_label else 36) * s, FONT_IDX_REGULAR if is_label else FONT_IDX_MEDIUM)
                col = muted if is_label else tinta
                for wl in wrap_px(draw, ln, f, max_text_w):
                    items.append(("text", wl, f, col, 14 * s))
            items.append(("space", 28 * s))

    total_h = 0
    measured: list[tuple[int, tuple[Any, ...]]] = []
    for it in items:
        if it[0] == "text":
            _, txt, f, _, gap = it
            bb = draw.textbbox((0, 0), txt, font=f)
            lh = bb[3] - bb[1]
            measured.append((lh + gap, it))
            total_h += lh + gap
        else:
            measured.append((it[1], it))
            total_h += it[1]

    y = safe_top + max(0, (safe_bottom - safe_top - total_h) // 2)
    for step_h, it in measured:
        if it[0] == "text":
            _, txt, f, col, _ = it
            bb = draw.textbbox((0, 0), txt, font=f)
            tw = bb[2] - bb[0]
            x = (w - tw) // 2 - bb[0]
            draw.text((x, y - bb[1]), txt, font=f, fill=col)
        elif it[0] == "rule":
            _, rh, rw, col = it
            x0 = (w - rw) // 2
            draw.rectangle([x0, y, x0 + rw, y + rh], fill=col)
        y += step_h

    img.resize((width, height), Image.LANCZOS).save(out_png)
    return out_png


# ---------------------------------------------------------------------------
# Generadores de video por escena
# ---------------------------------------------------------------------------

def ease_in_out_sine(u: float) -> float:
    u = max(0.0, min(1.0, u))
    return 0.5 - 0.5 * math.cos(math.pi * u)


def encode_still_scene(
    png_path: Path,
    out_mp4: Path,
    n_frames: int,
    fps: int,
    fade_in: float,
    fade_out: float,
) -> Path:
    dur = n_frames / fps
    fade_out_st = max(0.0, dur - fade_out)
    vf = (
        f"fade=t=in:st=0:d={fade_in:.4f}:color=white,"
        f"fade=t=out:st={fade_out_st:.4f}:d={fade_out:.4f}:color=white"
    )
    run_cmd([
        "ffmpeg", "-y", "-v", "error",
        "-loop", "1", "-framerate", str(fps), "-i", str(png_path),
        "-frames:v", str(n_frames),
        "-vf", vf,
        "-c:v", "libx264", "-crf", "16", "-preset", "fast",
        "-pix_fmt", "yuv420p", "-r", str(fps),
        str(out_mp4),
    ])
    return out_mp4


def encode_image_zoom_scene(
    img_path: Path,
    out_mp4: Path,
    width: int,
    height: int,
    bg_rgb: tuple[int, int, int],
    n_frames: int,
    fps: int,
    fade_in: float,
    fade_out: float,
) -> Path:
    """Centra la imagen encima de la franja de subtítulos con acercamiento suave sub-píxel."""
    safe_h = height - SUBTITLE_BAND_H
    pad_x = 36
    pad_y = 22
    max_w = width - 2 * pad_x
    max_h = safe_h - 2 * pad_y

    with Image.open(img_path).convert("RGB") as src:
        scale_fit = min(max_w / src.width, max_h / src.height)
        new_w = max(1, int(round(src.width * scale_fit)))
        new_h = max(1, int(round(src.height * scale_fit)))
        resized = src.resize((new_w, new_h), Image.LANCZOS)

    canvas = Image.new("RGB", (width, safe_h), bg_rgb)
    ox = (width - new_w) // 2
    oy = (safe_h - new_h) // 2
    canvas.paste(resized, (ox, oy))

    band_bytes = bytes(bg_rgb) * (width * SUBTITLE_BAND_H)
    dur = n_frames / fps
    fade_out_st = max(0.0, dur - fade_out)
    vf = (
        f"fade=t=in:st=0:d={fade_in:.4f}:color=white,"
        f"fade=t=out:st={fade_out_st:.4f}:d={fade_out:.4f}:color=white"
    )
    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{width}x{height}", "-r", str(fps),
        "-i", "-",
        "-vf", vf,
        "-c:v", "libx264", "-crf", "16", "-preset", "fast",
        "-pix_fmt", "yuv420p", "-r", str(fps),
        str(out_mp4),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    assert proc.stdin is not None
    cx, cy = width / 2.0, safe_h / 2.0
    denom = max(1, n_frames - 1)
    for i in range(n_frames):
        u = i / denom
        z = 1.0 + (IMAGE_ZOOM_MAX - 1.0) * u
        inv = 1.0 / z
        tx = cx * (1.0 - inv)
        ty = cy * (1.0 - inv)
        frame_top = canvas.transform(
            (width, safe_h),
            Image.AFFINE,
            (inv, 0.0, tx, 0.0, inv, ty),
            resample=Image.BILINEAR,
            fillcolor=bg_rgb,
        )
        proc.stdin.write(frame_top.tobytes())
        proc.stdin.write(band_bytes)
    proc.stdin.close()
    err = proc.stderr.read() if proc.stderr else b""
    proc.wait()
    if proc.returncode != 0:
        raise RuntimeError(f"Error codificando zoom de {img_path}: {err.decode('utf-8', 'replace')}")
    return out_mp4


def encode_vertical_scroll_scene(
    tall_img: Image.Image,
    out_mp4: Path,
    width: int,
    height: int,
    bg_rgb: tuple[int, int, int],
    n_frames: int,
    fps: int,
    fade_in: float,
    fade_out: float,
    hold_s: float = 0.65,
) -> Path:
    """Desplaza suavemente (sub-píxel) una imagen alta de arriba hacia abajo."""
    if tall_img.width != width:
        new_h = max(height, int(round(tall_img.height * (width / tall_img.width))))
        tall_img = tall_img.resize((width, new_h), Image.LANCZOS)

    total_h = max(height, tall_img.height)
    max_y = total_h - height
    dur = n_frames / fps
    fade_out_st = max(0.0, dur - fade_out)
    vf = (
        f"fade=t=in:st=0:d={fade_in:.4f}:color=white,"
        f"fade=t=out:st={fade_out_st:.4f}:d={fade_out:.4f}:color=white"
    )
    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{width}x{height}", "-r", str(fps),
        "-i", "-",
        "-vf", vf,
        "-c:v", "libx264", "-crf", "16", "-preset", "fast",
        "-pix_fmt", "yuv420p", "-r", str(fps),
        str(out_mp4),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    assert proc.stdin is not None

    hold_frames = min(int(round(hold_s * fps)), n_frames // 4)
    scroll_frames = max(1, n_frames - 2 * hold_frames - 1)

    for i in range(n_frames):
        if i <= hold_frames:
            u = 0.0
        elif i >= n_frames - 1 - hold_frames:
            u = 1.0
        else:
            u = (i - hold_frames) / scroll_frames
            # Mezcla suave: 80 % lineal + 20 % seno para arranque/frenado natural sin acelerar en exceso al centro
            u = 0.80 * u + 0.20 * ease_in_out_sine(u)
        y_off = max_y * u
        frame = tall_img.transform(
            (width, height),
            Image.AFFINE,
            (1.0, 0.0, 0.0, 0.0, 1.0, y_off),
            resample=Image.BILINEAR,
            fillcolor=bg_rgb,
        )
        proc.stdin.write(frame.tobytes())
    proc.stdin.close()
    err = proc.stderr.read() if proc.stderr else b""
    proc.wait()
    if proc.returncode != 0:
        raise RuntimeError(f"Error codificando desplazamiento en {out_mp4}: {err.decode('utf-8', 'replace')}")
    return out_mp4


def prepare_tall_image_canvas(
    img_path: Path,
    width: int,
    bg_rgb: tuple[int, int, int],
    side_margin: int = 30,
    top_margin: int = 36,
    bottom_margin: int = SUBTITLE_BAND_H + 24,
) -> Image.Image:
    with Image.open(img_path).convert("RGB") as src:
        inner_w = width - 2 * side_margin
        scaled_h = max(1, int(round(src.height * (inner_w / src.width))))
        resized = src.resize((inner_w, scaled_h), Image.LANCZOS)
    canvas = Image.new("RGB", (width, top_margin + scaled_h + bottom_margin), bg_rgb)
    canvas.paste(resized, (side_margin, top_margin))
    return canvas


def render_notebook_png(nb_path: Path, nb_tmp_dir: Path, scene_id: str) -> Path:
    nb_tmp_dir.mkdir(parents=True, exist_ok=True)
    run_cmd([
        JUPYTER_BIN, "nbconvert", "--to", "html",
        "--output-dir", str(nb_tmp_dir),
        str(nb_path),
    ])
    html_path = nb_tmp_dir / f"{nb_path.stem}.html"
    if not html_path.exists():
        raise RuntimeError(f"nbconvert no generó {html_path}")

    # Limpia rutas absolutas locales únicamente en el HTML temporal (sin tocar el .ipynb)
    html_text = html_path.read_text(encoding="utf-8")
    sanitized = re.sub(r"/Users/[^/\"'<>\s]+/TT", ".", html_text)
    clean_html = nb_tmp_dir / f"{scene_id}_{nb_path.stem}_clean.html"
    clean_html.write_text(sanitized, encoding="utf-8")

    png_path = nb_tmp_dir / f"{scene_id}_{nb_path.stem}.png"
    run_cmd([
        BRAVE_BIN,
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        f"--force-device-scale-factor={NOTEBOOK_SCALE}",
        f"--window-size={NOTEBOOK_CSS_W},{NOTEBOOK_CSS_H}",
        f"--screenshot={png_path}",
        clean_html.resolve().as_uri(),
    ])
    if not png_path.exists():
        raise RuntimeError(f"Brave no generó captura {png_path}")
    return png_path


def prepare_notebook_canvas(
    png_path: Path,
    width: int,
    height: int,
    bg_rgb: tuple[int, int, int],
) -> Image.Image:
    with Image.open(png_path).convert("RGB") as im:
        arr = np.asarray(im)
        non_white = np.where((arr < 250).any(axis=(1, 2)))[0]
        last_row = int(non_white[-1]) + 40 if len(non_white) > 0 else im.height
        cropped = im.crop((0, 0, im.width, min(im.height, last_row)))
        if cropped.width != width:
            new_h = max(height, int(round(cropped.height * (width / cropped.width))))
            cropped = cropped.resize((width, new_h), Image.LANCZOS)
        # Margen inferior para que el último contenido quede arriba de los subtítulos
        bottom_pad = SUBTITLE_BAND_H + 24
        canvas = Image.new("RGB", (width, max(height, cropped.height + bottom_pad)), bg_rgb)
        canvas.paste(cropped, (0, 0))
        return canvas


def inspect_clip_subtitle_collision(
    clip_path: Path,
    clip_dur: float,
    height: int,
    tmp_dir: Path,
) -> tuple[bool, str]:
    """Detecta si un clip tiene contenido en la franja inferior y su color de fondo uniforme."""
    probe_png = tmp_dir / f"_probe_{clip_path.stem}.png"
    bg_hex = "0xFFFFFF"
    has_collision = False
    uniform_bg = True
    try:
        for frac in (0.25, 0.55, 0.85, 0.95):
            ts = max(0.0, min(clip_dur - 0.1, clip_dur * frac))
            run_cmd([
                "ffmpeg", "-y", "-v", "error",
                "-ss", f"{ts:.3f}", "-i", str(clip_path),
                "-frames:v", "1", "-update", "1", str(probe_png),
            ])
            with Image.open(probe_png).convert("RGB") as im:
                arr = np.asarray(im, dtype=np.int16)
            corners = np.array([arr[4, 4], arr[4, -5], arr[-5, 4], arr[-5, -5]])
            if np.max(np.abs(corners - corners[0])) > 12:
                uniform_bg = False
            bg = corners[0]
            bg_hex = f"0x{int(bg[0]):02X}{int(bg[1]):02X}{int(bg[2]):02X}"
            diff = np.abs(arr - bg).max(axis=2)
            ys = np.where((diff > 15).any(axis=1))[0]
            if len(ys) > 0 and int(ys[-1]) >= height - SUBTITLE_BAND_H + 8:
                has_collision = True
    finally:
        if probe_png.exists():
            probe_png.unlink()
    return (has_collision and uniform_bg), bg_hex


def encode_clip_scene(
    clip_path: Path,
    out_mp4: Path,
    width: int,
    height: int,
    n_frames: int,
    fps: int,
    clip_dur: float,
    fade_in: float,
    fade_out: float,
    max_trim_s: float | None = None,
    pad_color: str = "white",
    protect_subtitle_band: bool = False,
) -> Path:
    exact_dur = n_frames / fps
    eff_clip_dur = min(clip_dur, max_trim_s) if max_trim_s is not None else clip_dur
    pad_s = max(0.0, exact_dur - eff_clip_dur) + 0.5
    fade_out_st = max(0.0, exact_dur - fade_out)

    filters = []
    if max_trim_s is not None:
        filters.append(f"trim=0:{max_trim_s:.6f},setpts=PTS-STARTPTS")
    filters.append(f"fps={fps}")

    if protect_subtitle_band:
        needs_lift, bg_hex = inspect_clip_subtitle_collision(clip_path, eff_clip_dur, height, out_mp4.parent)
        if needs_lift:
            safe_h = height - SUBTITLE_BAND_H + 14
            filters.extend([
                f"scale={width}:{safe_h}:force_original_aspect_ratio=decrease",
                f"pad={width}:{height}:(ow-iw)/2:6:{bg_hex}",
            ])
        else:
            filters.extend([
                f"scale={width}:{height}:force_original_aspect_ratio=decrease",
                f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2:{pad_color}",
            ])
    else:
        filters.extend([
            f"scale={width}:{height}:force_original_aspect_ratio=decrease",
            f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2:{pad_color}",
        ])

    filters.extend([
        "setsar=1",
        f"tpad=stop_mode=clone:stop_duration={pad_s:.4f}",
        f"trim=end_frame={n_frames}",
        "setpts=PTS-STARTPTS",
        f"fade=t=in:st=0:d={fade_in:.4f}:color=white",
        f"fade=t=out:st={fade_out_st:.4f}:d={fade_out:.4f}:color=white",
    ])
    run_cmd([
        "ffmpeg", "-y", "-v", "error",
        "-i", str(clip_path),
        "-an",
        "-vf", ",".join(filters),
        "-frames:v", str(n_frames),
        "-c:v", "libx264", "-crf", "16", "-preset", "fast",
        "-pix_fmt", "yuv420p", "-r", str(fps),
        str(out_mp4),
    ])
    return out_mp4


# ---------------------------------------------------------------------------
# Pipeline principal
# ---------------------------------------------------------------------------

def build_scene_visual(task: dict[str, Any]) -> tuple[str, Path]:
    scene_id = task["id"]
    visual = task["visual"]
    tipo = visual["tipo"]
    width, height = task["width"], task["height"]
    fps = task["fps"]
    n_frames = task["n_frames"]
    bg_rgb = task["bg_rgb"]
    formato = task["formato"]
    tarjetas = task["tarjetas"]
    scenes_dir = task["scenes_dir"]
    cards_dir = task["cards_dir"]
    nb_dir = task["nb_dir"]
    fade_in = task["fade_in"]
    fade_out = task["fade_out"]

    out_mp4 = scenes_dir / f"{scene_id}.mp4"

    if tipo == "tarjeta_portada":
        png = render_card_portada(cards_dir / f"{scene_id}.png", width, height, formato, tarjetas)
        encode_still_scene(png, out_mp4, n_frames, fps, fade_in, fade_out)
    elif tipo == "tarjeta_texto":
        png = render_card_texto(
            cards_dir / f"{scene_id}.png",
            width,
            height,
            formato,
            tarjetas,
            visual["titulo"],
            visual["lineas"],
        )
        encode_still_scene(png, out_mp4, n_frames, fps, fade_in, fade_out)
    elif tipo == "tarjeta_cierre":
        png = render_card_cierre(cards_dir / f"{scene_id}.png", width, height, formato, tarjetas)
        encode_still_scene(png, out_mp4, n_frames, fps, fade_in, fade_out)
    elif tipo == "imagen":
        src_path = REPO_ROOT / visual["fuente"]
        if visual.get("ajuste") == "alto_completo_con_desplazamiento":
            tall = prepare_tall_image_canvas(src_path, width, bg_rgb)
            encode_vertical_scroll_scene(tall, out_mp4, width, height, bg_rgb, n_frames, fps, fade_in, fade_out)
        else:
            encode_image_zoom_scene(src_path, out_mp4, width, height, bg_rgb, n_frames, fps, fade_in, fade_out)
    elif tipo == "clip":
        src_path = REPO_ROOT / visual["fuente"]
        encode_clip_scene(
            src_path, out_mp4, width, height, n_frames, fps,
            clip_dur=task["clip_dur"], fade_in=fade_in, fade_out=fade_out,
            protect_subtitle_band=True,
        )
    elif tipo == "grabacion_opcional":
        src_path = REPO_ROOT / visual["fuente"]
        encode_clip_scene(
            src_path, out_mp4, width, height, n_frames, fps,
            clip_dur=task["clip_dur"], fade_in=fade_in, fade_out=fade_out,
            max_trim_s=60.0, pad_color="black",
        )
    elif tipo == "notebook":
        src_path = REPO_ROOT / visual["fuente"]
        png = render_notebook_png(src_path, nb_dir, scene_id)
        tall = prepare_notebook_canvas(png, width, height, bg_rgb)
        encode_vertical_scroll_scene(tall, out_mp4, width, height, bg_rgb, n_frames, fps, fade_in, fade_out, hold_s=0.5)
    else:
        raise ValueError(f"Tipo visual no soportado: {tipo!r}")

    return scene_id, out_mp4


def main() -> int:
    t0_all = time.time()
    guion = json.loads(GUION_PATH.read_text(encoding="utf-8"))
    formato = guion["formato"]
    tarjetas = guion["tarjetas"]
    escenas = guion["escenas"]

    width, height = int(formato["resolucion"][0]), int(formato["resolucion"][1])
    fps = int(formato["fps"])
    voice = str(formato["voz"])
    rate_wpm = int(formato["velocidad_voz_ppm"])
    pausa_final = float(formato["pausa_final_escena_s"])
    dur_min = float(formato["duracion_minima_escena_s"])
    bg_rgb = hex_to_rgb(formato["fondo"])

    audio_dir = TMP_DIR / "audio"
    cards_dir = TMP_DIR / "cards"
    nb_dir = TMP_DIR / "notebooks"
    scenes_dir = TMP_DIR / "scenes"
    for d in (SALIDA_DIR, TMP_DIR, audio_dir, cards_dir, nb_dir, scenes_dir):
        d.mkdir(parents=True, exist_ok=True)

    print(f"[1/4] Generando narración con voz {voice} ({rate_wpm} ppm)...")
    timeline: list[dict[str, Any]] = []
    render_tasks: list[dict[str, Any]] = []
    cursor_s = 0.0

    for idx, esc in enumerate(escenas):
        scene_id = esc["id"]
        visual = esc["visual"]
        tipo = visual["tipo"]

        if tipo == "grabacion_opcional":
            src = REPO_ROOT / visual["fuente"]
            if not src.exists():
                print(f"  - {scene_id} ({tipo}): omitida (no existe {visual['fuente']})")
                timeline.append({
                    "id": scene_id,
                    "tipo": tipo,
                    "omitida": True,
                    "motivo_omision": f"Archivo no encontrado: {visual['fuente']}",
                    "inicio_s": None,
                    "fin_s": None,
                    "duracion_escena_s": 0.0,
                    "duracion_audio_s": 0.0,
                    "subtitulo": esc["subtitulo"],
                    "bloques_subtitulo": [],
                })
                continue

        wav_path, audio_dur = generate_narration(scene_id, esc["narracion"], voice, rate_wpm, audio_dir)
        base_dur = max(audio_dur + pausa_final, dur_min)
        clip_dur: float | None = None

        if tipo == "clip":
            clip_dur = probe_duration(REPO_ROOT / visual["fuente"])
            target_dur = max(base_dur, clip_dur)
        elif tipo == "grabacion_opcional":
            clip_dur = probe_duration(REPO_ROOT / visual["fuente"])
            target_dur = max(base_dur, min(clip_dur, 60.0))
        elif tipo == "notebook":
            target_dur = max(base_dur, float(visual.get("segundos_desplazamiento", 0.0)))
        else:
            target_dur = base_dur

        n_frames = int(math.ceil(target_dur * fps))
        exact_dur = n_frames / fps

        padded_wav = pad_audio_to_duration(wav_path, audio_dir / f"{scene_id}_padded.wav", exact_dur, AUDIO_LEAD_S)

        start_s = cursor_s
        end_s = cursor_s + exact_dur
        cursor_s = end_s

        fade_in = 0.35 if idx == 0 else FADE_DUR_S
        fade_out = 0.45 if idx == len(escenas) - 1 else FADE_DUR_S

        entry = {
            "id": scene_id,
            "tipo": tipo,
            "omitida": False,
            "inicio_s": round(start_s, 4),
            "fin_s": round(end_s, 4),
            "duracion_escena_s": round(exact_dur, 4),
            "n_frames": n_frames,
            "duracion_audio_s": round(audio_dur, 4),
            "duracion_clip_s": round(clip_dur, 4) if clip_dur is not None else None,
            "subtitulo": esc["subtitulo"],
            "audio_padded": str(padded_wav),
            "scene_mp4": str(scenes_dir / f"{scene_id}.mp4"),
        }
        timeline.append(entry)
        render_tasks.append({
            "id": scene_id,
            "visual": visual,
            "width": width,
            "height": height,
            "fps": fps,
            "n_frames": n_frames,
            "bg_rgb": bg_rgb,
            "formato": formato,
            "tarjetas": tarjetas,
            "scenes_dir": scenes_dir,
            "cards_dir": cards_dir,
            "nb_dir": nb_dir,
            "clip_dur": clip_dur,
            "fade_in": fade_in,
            "fade_out": fade_out,
        })
        print(f"  - {scene_id:22s} | {tipo:16s} | audio={audio_dur:5.2f}s | escena={exact_dur:5.2f}s | [{start_s:6.2f}s .. {end_s:6.2f}s]")

    print(f"[2/4] Generando subtítulos ASS y SRT (duración total planeada: {cursor_s:.2f}s = {cursor_s/60:.2f} min)...")
    cues = write_subtitles(timeline, width, height, OUTPUT_ASS, OUTPUT_SRT)
    print(f"  - {len(cues)} bloques escritos en {OUTPUT_SRT.relative_to(REPO_ROOT)} y {OUTPUT_ASS.relative_to(REPO_ROOT)}")

    print(f"[3/4] Renderizando {len(render_tasks)} escenas visuales...")
    # Renderizamos en paralelo con hasta 3 workers para acelerar sin saturar memoria/Brave
    # (Los notebooks se ejecutan secuencialmente primero para evitar conflictos de perfiles Brave)
    nb_tasks = [t for t in render_tasks if t["visual"]["tipo"] == "notebook"]
    other_tasks = [t for t in render_tasks if t["visual"]["tipo"] != "notebook"]

    for t in nb_tasks:
        ts = time.time()
        sid, path = build_scene_visual(t)
        print(f"  ✓ {sid:22s} ({t['visual']['tipo']}) en {time.time() - ts:.1f}s -> {path.name}")

    max_workers = min(3, max(1, (os.cpu_count() or 2) // 2))
    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as pool:
        futs = {pool.submit(build_scene_visual, t): (t, time.time()) for t in other_tasks}
        for fut in concurrent.futures.as_completed(futs):
            t, ts = futs[fut]
            sid, path = fut.result()
            print(f"  ✓ {sid:22s} ({t['visual']['tipo']}) en {time.time() - ts:.1f}s -> {path.name}")

    print("[4/4] Ensamblando MP4 final con audio mezclado y subtítulos quemados...")
    active_entries = [e for e in timeline if not e["omitida"]]
    v_concat_list = TMP_DIR / "concat_video.txt"
    a_concat_list = TMP_DIR / "concat_audio.txt"
    v_concat_list.write_text(
        "\n".join(f"file '{Path(e['scene_mp4']).resolve()}'" for e in active_entries) + "\n",
        encoding="utf-8",
    )
    a_concat_list.write_text(
        "\n".join(f"file '{Path(e['audio_padded']).resolve()}'" for e in active_entries) + "\n",
        encoding="utf-8",
    )

    ass_escaped = str(OUTPUT_ASS.resolve()).replace("\\", r"\\").replace(":", r"\:").replace("'", r"\'")
    run_cmd([
        "ffmpeg", "-y", "-v", "error",
        "-f", "concat", "-safe", "0", "-i", str(v_concat_list),
        "-f", "concat", "-safe", "0", "-i", str(a_concat_list),
        "-vf", f"ass='{ass_escaped}'",
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", str(fps),
        "-c:a", "aac", "-b:a", "160k", "-ar", str(AUDIO_SR), "-ac", "2",
        "-movflags", "+faststart",
        str(OUTPUT_MP4),
    ])

    final_probe = ffprobe_json(OUTPUT_MP4)
    final_dur = float(final_probe["format"]["duration"])
    final_size_mb = OUTPUT_MP4.stat().st_size / (1024 * 1024)

    METADATA_JSON.write_text(
        json.dumps(
            {
                "output_mp4": str(OUTPUT_MP4.relative_to(REPO_ROOT)),
                "output_srt": str(OUTPUT_SRT.relative_to(REPO_ROOT)),
                "duracion_planeada_s": round(cursor_s, 4),
                "duracion_final_s": round(final_dur, 4),
                "peso_mb": round(final_size_mb, 3),
                "escenas": timeline,
                "cues": cues,
                "ffprobe": final_probe,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    print(
        f"Listo en {time.time() - t0_all:.1f}s -> {OUTPUT_MP4.relative_to(REPO_ROOT)} "
        f"({final_dur:.2f}s / {final_dur/60:.2f} min, {final_size_mb:.2f} MB)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
