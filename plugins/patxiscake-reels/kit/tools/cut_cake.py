#!/usr/bin/env python3
"""Recorta las fotos reales de la tarta (assets/refs/cake-*.jpg) con fondo transparente.

Fondo, tabla, sombras y pala son poco saturados; la tarta (amarillo/caramelo) sí lo está.
Máscara = saturación alta, se queda solo con la mancha conectada que contiene el centro
de la tarta, se rellenan agujeros (brillos) y se suaviza el borde. Solo Pillow.
Salida: assets/refs/cut/cake-whole.png y cake-slice.png
"""
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
REFS = ROOT / "assets" / "refs"
OUT = REFS / "cut"

# archivo -> (caja de trabajo, semilla dentro de la tarta, umbral de saturación)
JOBS = {
    "cake-whole": ((470, 170, 1030, 740), (750, 430), 70),
    "cake-slice": ((330, 150, 1052, 650), (700, 450), 45),
}
# la tarta entera se intersecta con una elipse para quitar la sombra marrón de abajo a la derecha
ELLIPSE = {
    "cake-whole": (492, 188, 1012, 730),
}


def keep_component(mask, seed):
    """Conserva solo la región blanca conectada a seed y rellena sus agujeros."""
    work = mask.copy()
    ImageDraw.floodfill(work, seed, 128)
    blob = work.point(lambda v: 255 if v == 128 else 0)
    # rellenar agujeros: lo que no es fondo alcanzable desde el borde
    inv = ImageChops.invert(blob)
    w, h = inv.size
    for s in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)] + \
             [(x, 0) for x in range(0, w, 8)] + [(x, h - 1) for x in range(0, w, 8)] + \
             [(0, y) for y in range(0, h, 8)] + [(w - 1, y) for y in range(0, h, 8)]:
        if inv.getpixel(s) == 255:
            ImageDraw.floodfill(inv, s, 128)
    return inv.point(lambda v: 0 if v == 128 else 255)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, (box, seed, sat_min) in JOBS.items():
        img = Image.open(REFS / f"{name}.jpg").convert("RGB").crop(box)
        s = img.convert("HSV").getchannel("S")
        mask = s.point(lambda v: 255 if v >= sat_min else 0)
        mask = mask.filter(ImageFilter.MedianFilter(5))
        mask = keep_component(mask, (seed[0] - box[0], seed[1] - box[1]))
        if name in ELLIPSE:
            e = ELLIPSE[name]
            ell = Image.new("L", mask.size, 0)
            ImageDraw.Draw(ell).ellipse((e[0] - box[0], e[1] - box[1], e[2] - box[0], e[3] - box[1]), fill=255)
            mask = ImageChops.multiply(mask, ell)
        mask = mask.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
        rgba = img.copy()
        rgba.putalpha(mask)
        rgba = rgba.crop(mask.point(lambda v: 255 if v > 20 else 0).getbbox())
        rgba.save(OUT / f"{name}.png")
        print(name, rgba.size)


if __name__ == "__main__":
    main()
