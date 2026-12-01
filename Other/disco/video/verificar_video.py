#!/usr/bin/env python3
"""Verifica el MP4 final y el archivo SRT contra guion_video.json.

Extrae un cuadro a mitad de cada escena desde el MP4 final, genera la hoja
de contacto en Other/disco/video/salida/revision/hoja.jpg, y ejecuta la
comprobación exacta de texto entre subtitulos.srt y guion_video.json.
"""

from __future__ import annotations

import json
import math
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFont

SCRIPT_PATH = Path(__file__).resolve()
VIDEO_DIR = SCRIPT_PATH.parent
REPO_ROOT = SCRIPT_PATH.parents[3]
GUION_PATH = VIDEO_DIR / "guion_video.json"
SALIDA_DIR = VIDEO_DIR / "salida"
TMP_DIR = SALIDA_DIR / "tmp"
REV_DIR = SALIDA_DIR / "revision"

MP4_PATH = SALIDA_DIR / "Video_TT_2026-B039.mp4"
SRT_PATH = SALIDA_DIR / "subtitulos.srt"
METADATA_PATH = TMP_DIR / "metadata_escenas.json"
VERIF_JSON = TMP_DIR / "verificacion.json"


def run_cmd(cmd: list[str]) -> str:
    res = subprocess.run(cmd, check=True, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return res.stdout


def parse_srt_time(ts: str) -> float:
    m = re.match(r"(\d+):(\d+):(\d+),(\d+)", ts.strip())
    if not m:
        raise ValueError(f"Timestamp SRT inválido: {ts!r}")
    h, mi, s, ms = map(int, m.groups())
    return h * 3600.0 + mi * 60.0 + s + ms / 1000.0


def parse_srt(path: Path) -> list[dict[str, Any]]:
    raw = path.read_text(encoding="utf-8").strip()
    entries: list[dict[str, Any]] = []
    if not raw:
        return entries
    for chunk in re.split(r"\n\s*\n", raw):
        lines = chunk.splitlines()
        if len(lines) < 3:
            continue
        idx = int(lines[0].strip())
        t_parts = lines[1].split("-->")
        start_s = parse_srt_time(t_parts[0])
        end_s = parse_srt_time(t_parts[1])
        text_lines = lines[2:]
        entries.append({
            "index": idx,
            "start_s": start_s,
            "end_s": end_s,
            "lines": text_lines,
            "text": "\n".join(text_lines),
        })
    return entries


def extract_mid_frames(meta: dict[str, Any]) -> list[tuple[str, Path, float]]:
    REV_DIR.mkdir(parents=True, exist_ok=True)
    # Limpia imágenes previas que ya no apliquen
    for old in REV_DIR.glob("*.jpg"):
        old.unlink()

    extracted: list[tuple[str, Path, float]] = []
    for esc in meta["escenas"]:
        if esc["omitida"]:
            continue
        mid_s = 0.5 * (esc["inicio_s"] + esc["fin_s"])
        out_jpg = REV_DIR / f"{esc['id']}.jpg"
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error",
                "-ss", f"{mid_s:.4f}",
                "-i", str(MP4_PATH),
                "-frames:v", "1", "-q:v", "2", "-update", "1",
                str(out_jpg),
            ],
            check=True,
        )
        extracted.append((esc["id"], out_jpg, mid_s))
    return extracted


def build_contact_sheet(frames: list[tuple[str, Path, float]], out_path: Path, font_path: str) -> Path:
    cols = 4
    rows = math.ceil(len(frames) / cols)
    tw, th = 480, 270
    label_h = 34
    pad = 16
    cell_w = tw + pad
    cell_h = th + label_h + pad

    sheet_w = cols * cell_w + pad
    sheet_h = rows * cell_h + pad
    sheet = Image.new("RGB", (sheet_w, sheet_h), (242, 244, 248))
    draw = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype(font_path, 20, index=1)
    except OSError:
        font = ImageFont.load_default()

    for idx, (sid, jpg_path, mid_s) in enumerate(frames):
        r, c = divmod(idx, cols)
        x = pad + c * cell_w
        y = pad + r * cell_h
        with Image.open(jpg_path).convert("RGB") as im:
            thumb = im.resize((tw, th), Image.LANCZOS)
        # Borde sutil alrededor de cada cuadro
        draw.rectangle([x - 1, y - 1, x + tw, y + th], outline=(190, 198, 210), width=1)
        sheet.paste(thumb, (x, y))
        draw.text((x + 4, y + th + 6), f"{sid}  @{mid_s:.1f}s", fill=(10, 20, 50), font=font)

    sheet.save(out_path, quality=90)
    return out_path


def verify_srt_against_json(guion: dict[str, Any], meta: dict[str, Any], srt_cues: list[dict[str, Any]]) -> dict[str, Any]:
    guion_by_id = {e["id"]: e for e in guion["escenas"]}
    results: list[dict[str, Any]] = []
    all_ok = True
    used_indices: set[int] = set()

    for esc in meta["escenas"]:
        sid = esc["id"]
        expected = guion_by_id[sid]["subtitulo"]
        if esc["omitida"]:
            results.append({
                "id": sid,
                "omitida": True,
                "ok": True,
                "n_bloques": 0,
                "max_lineas_bloque": 0,
                "max_chars_linea": 0,
            })
            continue

        # Selecciona los cues cuyo punto medio cae dentro de la escena
        scene_cues = [
            c for c in srt_cues
            if esc["inicio_s"] - 1e-3 <= 0.5 * (c["start_s"] + c["end_s"]) <= esc["fin_s"] + 1e-3
        ]
        for c in scene_cues:
            used_indices.add(c["index"])

        rebuilt = " ".join(" ".join(c["lines"]) for c in scene_cues)
        exact_match = rebuilt == expected
        max_lines = max((len(c["lines"]) for c in scene_cues), default=0)
        max_chars = max((len(ln) for c in scene_cues for ln in c["lines"]), default=0)
        ok = exact_match and max_lines <= 2 and max_chars <= 60
        if not ok:
            all_ok = False
        results.append({
            "id": sid,
            "omitida": False,
            "ok": ok,
            "exact_match": exact_match,
            "n_bloques": len(scene_cues),
            "max_lineas_bloque": max_lines,
            "max_chars_linea": max_chars,
            "esperado": expected if not exact_match else None,
            "obtenido": rebuilt if not exact_match else None,
        })

    unused = [c["index"] for c in srt_cues if c["index"] not in used_indices]
    if unused:
        all_ok = False

    # Verificar que no haya traslapes de tiempos en SRT
    overlaps = []
    for a, b in zip(srt_cues, srt_cues[1:]):
        if b["start_s"] < a["end_s"] - 1e-3:
            overlaps.append((a["index"], b["index"], a["end_s"], b["start_s"]))
    if overlaps:
        all_ok = False

    return {
        "all_ok": all_ok,
        "total_cues": len(srt_cues),
        "unused_cues": unused,
        "overlaps": overlaps,
        "escenas": results,
    }


def main() -> int:
    guion = json.loads(GUION_PATH.read_text(encoding="utf-8"))
    meta = json.loads(METADATA_PATH.read_text(encoding="utf-8"))

    # 1. ffprobe del MP4 final
    probe = json.loads(run_cmd([
        "ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(MP4_PATH),
    ]))
    v_stream = next(s for s in probe["streams"] if s["codec_type"] == "video")
    a_stream = next(s for s in probe["streams"] if s["codec_type"] == "audio")
    size_bytes = MP4_PATH.stat().st_size

    # 2. Extracción de cuadros del MP4 final y hoja de contacto
    frames = extract_mid_frames(meta)
    hoja_path = build_contact_sheet(frames, REV_DIR / "hoja.jpg", guion["formato"]["fuente"])

    # 3. Verificación exacta de SRT vs JSON
    srt_cues = parse_srt(SRT_PATH)
    srt_check = verify_srt_against_json(guion, meta, srt_cues)

    summary = {
        "mp4": {
            "ruta": str(MP4_PATH.relative_to(REPO_ROOT)),
            "duracion_s": float(probe["format"]["duration"]),
            "peso_bytes": size_bytes,
            "peso_mb": round(size_bytes / (1024 * 1024), 3),
            "resolucion": f"{v_stream['width']}x{v_stream['height']}",
            "fps": v_stream["r_frame_rate"],
            "avg_fps": v_stream["avg_frame_rate"],
            "video_codec": v_stream["codec_name"],
            "pix_fmt": v_stream["pix_fmt"],
            "video_bitrate_kbps": round(int(v_stream.get("bit_rate", 0)) / 1000, 1),
            "audio_codec": a_stream["codec_name"],
            "audio_sample_rate": int(a_stream["sample_rate"]),
            "audio_channels": int(a_stream["channels"]),
            "audio_bitrate_kbps": round(int(a_stream.get("bit_rate", 0)) / 1000, 1),
        },
        "cuadros_extraidos": len(frames),
        "hoja_contacto": str(hoja_path.relative_to(REPO_ROOT)),
        "srt_check": srt_check,
    }
    VERIF_JSON.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

    print("=== FFPROBE MP4 FINAL ===")
    for k, v in summary["mp4"].items():
        print(f"  {k}: {v}")
    print(f"=== CUADROS EXTRAIDOS: {len(frames)} -> {REV_DIR.relative_to(REPO_ROOT)} ===")
    print(f"=== COMPROBACION SRT vs JSON: all_ok={srt_check['all_ok']} (cues={srt_check['total_cues']}, overlaps={len(srt_check['overlaps'])}, unused={len(srt_check['unused_cues'])}) ===")
    for r in srt_check["escenas"]:
        if r["omitida"]:
            print(f"  [OMITIDA] {r['id']}")
        else:
            status = "OK" if r["ok"] else "FAIL"
            print(f"  [{status:4s}] {r['id']:22s} | bloques={r['n_bloques']} | max_lin={r['max_lineas_bloque']} | max_ch={r['max_chars_linea']}")
            if not r["exact_match"]:
                print(f"         esperado: {r['esperado']!r}")
                print(f"         obtenido: {r['obtenido']!r}")

    return 0 if srt_check["all_ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
