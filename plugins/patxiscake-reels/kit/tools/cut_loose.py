#!/usr/bin/env python3
"""Recorta una hoja de sprites sobre fondo blanco SIN cuadrícula fija: filas por proyección y,
en cada fila, columnas por proyección. Usa la máscara de tools/cut_sheets.py.

Uso:  python3 tools/cut_loose.py HOJA.png SALIDA_DIR nombre1,nombre2,-,nombre4,...
Los nombres van en orden de lectura; «-» descarta ese sprite. Guarda <SALIDA_DIR>/<nombre>.png con alfa.
"""
import sys
from pathlib import Path
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cut_sheets import figure_mask, runs  # noqa: E402

PAD = 8


def cut(sheet, out_dir, names):
    img = Image.open(sheet).convert("RGBA")
    mask = figure_mask(img)
    w, h = mask.size
    px = mask.load()
    rows_prof = [sum(1 for x in range(0, w, 2) if px[x, y] > 128) for y in range(h)]
    boxes = []
    for y0, y1, _ in runs(rows_prof, max(6, int(h * 0.02))):
        cols_prof = [sum(1 for y in range(y0, y1, 2) if px[x, y] > 128) for x in range(w)]
        for x0, x1, _ in runs(cols_prof, max(6, int(w * 0.012))):
            band = [sum(1 for x in range(x0, x1, 2) if px[x, y] > 128) for y in range(y0, y1)]
            ys = [i for i, v in enumerate(band) if v]
            boxes.append((x0, y0 + ys[0], x1, y0 + ys[-1] + 1))
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    print(f"{Path(sheet).name}: {len(boxes)} sprites, {len(names)} nombres")
    for box, name in zip(boxes, names):
        if name == "-":
            continue
        x0, y0, x1, y1 = box
        b = (max(0, x0 - PAD), max(0, y0 - PAD), min(w, x1 + PAD), min(h, y1 + PAD))
        sp = img.crop(b)
        sp.putalpha(mask.crop(b))
        sp.save(out_dir / f"{name}.png")
        print(f"  {name}: {sp.size}")


if __name__ == "__main__":
    cut(sys.argv[1], sys.argv[2], sys.argv[3].split(","))
