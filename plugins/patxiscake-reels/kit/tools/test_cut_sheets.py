#!/usr/bin/env python3
"""Prueba del recortador con hojas sintéticas (no toca assets/).

Crea en una carpeta temporal:
  - patxi-a.png  (6×2, 3840×2160 como un 4K de Gemini): figuras con trazo oscuro, brillo
    blanco en los ojos, una marca «!!» suelta en la celda 3, la celda 11 vacía y las
    celdas 7 y 8 pegadas entre sí.
  - props-gift.png (6×4, 1536×1024 como ChatGPT): objetos con interior blanco (plato).
  - bg-a.png (3×1): tres paneles de color con medianiles blancos.
Recorta con tools/cut_sheets.py usando el sheets.json real y comprueba nombres, celdas que
faltan, altura relativa, transparencia y que el blanco interior se conserva.

Uso:  python3 tools/test_cut_sheets.py [--keep DIR]
"""
import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
INK = (58, 36, 24)


def figure(d, cx, foot, h, colour, arms_up=False):
    """Muñeco chibi: cabeza grande, cuerpo, piernas; ojos con brillo blanco."""
    head = h * 0.45
    body_top = foot - h * 0.55
    d.rounded_rectangle((cx - h * 0.18, body_top, cx + h * 0.18, foot - h * 0.12), 20,
                        fill=colour, outline=INK, width=8)
    for dx in (-0.09, 0.05):
        d.rectangle((cx + dx * h, foot - h * 0.14, cx + (dx + 0.05) * h, foot), fill=INK)
    d.ellipse((cx - head / 2, body_top - head + 10, cx + head / 2, body_top + 10),
              fill=(250, 214, 180), outline=INK, width=8)
    eye_y = body_top - head * 0.45
    for ex in (-0.12, 0.12):
        x = cx + ex * h
        d.ellipse((x - 14, eye_y - 14, x + 14, eye_y + 14), fill=INK)
        d.ellipse((x - 5, eye_y - 9, x + 3, eye_y - 1), fill=(255, 255, 255))  # brillo
    if arms_up:
        d.line((cx - h * 0.18, body_top + 20, cx - h * 0.3, body_top - head * 1.4), fill=INK, width=14)
        d.line((cx + h * 0.18, body_top + 20, cx + h * 0.3, body_top - head * 1.4), fill=INK, width=14)
    return eye_y


def make_patxi(path):
    W, H, cols, rows = 3840, 2160, 6, 2
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)
    cw, rh = W / cols, H / rows
    base = 760
    probes = {}
    for i in range(cols * rows):
        c, r = i % cols, i // cols
        if i == 10:  # celda 11 vacía
            continue
        cx, foot = cw * (c + 0.5), rh * (r + 1) - 90
        arms = i == 8  # «cheer»: brazos arriba, más alto
        if i in (6, 7):  # 7 y 8 pegadas: se desplazan hacia el centro común
            cx += 120 if i == 6 else -120
        eye_y = figure(d, cx, foot, base, (60, 60, 60), arms_up=arms)
        probes[i] = (round(cx - 0.12 * base - 1), round(eye_y - 5))
        if i == 2:  # «!!» suelto encima de la cabeza, separado
            for k in (0, 40):
                d.rectangle((cx + 160 + k, foot - base - 150, cx + 172 + k, foot - base - 90), fill=INK)
    # puente entre 7 y 8 para que formen un solo tramo
    d.rectangle((cw * 0.5, rh * 2 - 300, cw * 1.5, rh * 2 - 280), fill=INK)
    im.save(path)
    return probes


def make_props(path):
    W, H, cols, rows = 1536, 1024, 6, 4
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)
    cw, rh = W / cols, H / rows
    for i in range(cols * rows):
        c, r = i % cols, i // cols
        cx, cy = cw * (c + 0.5), rh * (r + 0.5)
        if i == 0:  # plato blanco con borde: el interior debe quedar opaco
            d.ellipse((cx - 90, cy - 45, cx + 90, cy + 45), fill="white", outline=INK, width=6)
        else:
            d.rounded_rectangle((cx - 60, cy - 60 + (i % 3) * 8, cx + 60, cy + 60), 14,
                                fill=(30 + i * 8, 120, 200 - i * 5), outline=INK, width=5)
    im.save(path)
    return (round(cw * 0.5), round(rh * 0.5))


def make_bg(path):
    W, H = 1920, 1080
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)
    pw, ph = 560, 996
    gap = (W - 3 * pw) / 4
    for k, col in enumerate([(244, 234, 219), (200, 230, 240), (40, 50, 90)]):
        x0 = gap + k * (pw + gap)
        d.rectangle((x0, 42, x0 + pw, 42 + ph), fill=col)
        d.rectangle((x0 + 40, 600, x0 + pw - 40, 42 + ph), fill=(255, 255, 255))  # suelo blanco interior
    im.save(path)


def main():
    keep = sys.argv[sys.argv.index("--keep") + 1] if "--keep" in sys.argv else None
    tmp = Path(keep) if keep else Path(tempfile.mkdtemp(prefix="cut-test-"))
    tmp.mkdir(parents=True, exist_ok=True)
    sheets, out, man = tmp / "sheets", tmp / "cut", tmp / "sprites.json"
    sheets.mkdir(exist_ok=True)
    probes = make_patxi(sheets / "patxi-a.png")
    plate_probe = make_props(sheets / "props-gift.png")
    make_bg(sheets / "bg-a.jpg")

    t = time.time()
    r = subprocess.run([sys.executable, str(ROOT / "tools" / "cut_sheets.py"),
                        "patxi-a", "props-gift", "bg-a",
                        "--sheets-dir", str(sheets), "--out", str(out), "--manifest", str(man)],
                       capture_output=True, text=True)
    print(r.stdout + r.stderr, end="")
    print(f"tiempo: {time.time() - t:.1f} s")
    assert r.returncode == 0, "el recortador falló"

    fails = []

    def check(cond, msg):
        print(("  ok   " if cond else "  FAIL ") + msg)
        if not cond:
            fails.append(msg)

    data = json.loads(man.read_text())
    by = {Path(s["file"]).stem: s for s in data["sprites"]}
    pat = [k for k in by if k.startswith("patxi-")]
    check(len(pat) == 11, f"patxi-a: 11 sprites ({len(pat)})")
    check("patxi-worried" not in by, "la celda vacía (worried) se marca como falta y no desplaza nombres")
    check("patxi-walk" in by and by["patxi-walk"].get("facing") == "right", "patxi-walk existe y lleva facing=right")
    check(abs(by["patxi-idle"]["rel_height"] - 0.92) < 0.01, f"rel_height idle = 0.92 ({by['patxi-idle']['rel_height']})")
    check(by["patxi-cheer"]["rel_height"] > 0.98, f"cheer (brazos arriba) más alto ({by['patxi-cheer']['rel_height']})")
    check(by["patxi-wave"]["height"] > by["patxi-talk"]["height"] + 50, "la marca «!!» se une a su sprite (wave)")
    w7, w8 = by["patxi-surprised"]["width"], by["patxi-think"]["width"]
    check(w7 < 640 and w8 < 640, f"sprites pegados 7 y 8 partidos por la cuadrícula ({w7}, {w8})")
    check(data["characters"].get("patxi") == 0.92, "sprites.json incluye la altura de cada personaje")

    idle = Image.open(out / "patxi-idle.png")
    sp = by["patxi-idle"]
    print(f"  patxi-idle: {idle.size}, modo {idle.mode}")
    check(idle.mode == "RGBA" and idle.getpixel((2, 2))[3] == 0, "esquina transparente")
    # brillo del ojo: buscar un píxel blanco opaco dentro del sprite
    px = idle.load()
    whites = sum(1 for y in range(idle.height) for x in range(idle.width)
                 if px[x, y][3] == 255 and px[x, y][0] > 240 and px[x, y][1] > 240)
    check(whites > 20, f"el brillo blanco de los ojos sigue opaco ({whites} px)")

    plate = Image.open(out / "prop-box-closed.png")
    cx, cy = plate.width // 2, plate.height // 2
    check(plate.getpixel((cx, cy))[3] == 255 and plate.getpixel((cx, cy))[0] > 240,
          "interior blanco del plato opaco")
    props = [k for k in by if k.startswith("prop-")]
    check(len(props) == 24, f"props-gift: 24 sprites ({len(props)})")

    bgs = sorted(k for k in by if k.startswith("bg-"))
    check(bgs == ["bg-cafe", "bg-kitchen", "bg-seoul-night"], f"fondos: {bgs}")
    bg = Image.open(out / "bg-kitchen.png")
    check(bg.mode == "RGB" and abs(bg.width - 560) <= 8 and abs(bg.height - 996) <= 8,
          f"fondo sin transparencia y a su tamaño ({bg.mode} {bg.size})")

    for c in ("patxi-a", "props-gift", "bg-a", "_all"):
        check((out / "_contact" / f"{c}.png").exists(), f"hoja de contacto {c}.png")
    print(f"carpeta de la prueba: {tmp}")
    if fails:
        sys.exit(f"{len(fails)} comprobaciones fallidas")
    print("todo correcto")


if __name__ == "__main__":
    main()
