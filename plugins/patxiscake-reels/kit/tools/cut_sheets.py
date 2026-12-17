#!/usr/bin/env python3
"""Recorta las sprite sheets de assets/sprites/ en PNG individuales con fondo transparente.

La lista de hojas, su cuadrícula y los nombres de cada celda salen de
assets/sprites/sheets.json (la misma fuente que genera PROMPT-sprite-sheets.md con
tools/sheets_doc.py). Aquí no hay nombres escritos a mano.

Cómo corta (solo Pillow):
  1. Máscara de figura: el blanco conectado al borde es fondo (flood fill a escala de
     trabajo <= 1600 px y refinado a resolución completa). El blanco interior (ojos,
     platos, marcos) se conserva porque no toca el borde.
  2. Celdas: proyecciones por filas y, en cada fila, por columnas. Cada tramo se asigna
     a la celda de la cuadrícula declarada en la que cae su centro, así una marca suelta
     («!!», gotas) se une a su sprite y un sprite que falta no desplaza los nombres.
     Si dos sprites se tocan y forman un tramo ancho, se parte por la cuadrícula.
  3. Cada celda se recorta al bbox de su figura y se guarda como <prefijo>-<nombre>.png.
  4. Personajes: rel_height = alto del sprite / alto de la celda «anchor» de su hoja ×
     altura del personaje en assets/characters/characters.json (1.0 = Yuki/Rafa).
  5. Hoja de contacto de control en assets/sprites/cut/_contact/<hoja>.png (y _all.png):
     personajes a escala real sobre una línea de suelo, celdas que faltan en rojo.
  6. Actualiza assets/sprites/sprites.json (las entradas de hojas no procesadas se conservan).

Uso:
  python3 tools/cut_sheets.py                  todas las hojas presentes
  python3 tools/cut_sheets.py patxi-a props-gift
  python3 tools/cut_sheets.py --list           estado de cada hoja (falta / lista / recortada)
  Opciones: --sheets-dir DIR --out DIR --manifest FILE --spec FILE (para pruebas).
"""
import argparse
import json
import math
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SPEC = ROOT / "assets" / "sprites" / "sheets.json"
SHEETS = ROOT / "assets" / "sprites"
OUT = SHEETS / "cut"
MANIFEST = SHEETS / "sprites.json"
CHARACTERS = ROOT / "assets" / "characters" / "characters.json"

WHITE_TOL = 28       # distancia al blanco que cuenta como fondo
WORK_MAX = 1600      # lado máximo para el flood fill
MIN_GAP_FRAC = 0.006 # hueco mínimo entre tramos, en fracción del lado de la hoja
MIN_MASS_FRAC = 0.03   # tramos más estrechos que esto (frente al mayor) son motas sueltas
PAD = 6              # margen transparente alrededor de cada sprite
ALPHA_KINDS = {"character", "face", "group", "extra", "prop", "sticker"}


# ---------------------------------------------------------------- spec

def load_spec(path=SPEC):
    data = json.loads(Path(path).read_text())
    sets = data.get("pose_sets", {})
    prefixes = data["prefixes"]
    sheets, seen = [], {}
    for sh in data["sheets"]:
        cells = sh["cells"]
        if isinstance(cells, str):
            cells = sets[cells.lstrip("@")]
        cols, rows = sh["grid"]
        if len(cells) != cols * rows:
            raise SystemExit(f"sheets.json: {sh['id']} tiene {len(cells)} celdas y su "
                             f"cuadrícula {cols}×{rows} pide {cols * rows}")
        prefix = prefixes[sh["kind"]].format(character=sh.get("character", ""))
        sh = dict(sh, cells=cells, prefix=prefix)
        if sh["kind"] == "character" and sh.get("anchor") not in {c["name"] for c in cells}:
            raise SystemExit(f"sheets.json: {sh['id']} no tiene la celda anchor «{sh.get('anchor')}»")
        for c in cells:
            if c["name"] == "anchor":
                continue
            out = f"{prefix}-{c['name']}"
            if out in seen and seen[out] != sh["id"]:
                raise SystemExit(f"sheets.json: {out} sale en {seen[out]} y en {sh['id']}")
            seen[out] = sh["id"]
        sheets.append(sh)
    return sheets


def char_heights():
    if not CHARACTERS.exists():
        return {}
    data = json.loads(CHARACTERS.read_text())
    return {k: v["height"] for k, v in data.items() if isinstance(v, dict) and "height" in v}


# ---------------------------------------------------------------- máscara

def figure_mask(img):
    """Máscara L (255 = figura): fondo = blanco conectado con el borde."""
    rgb = img.convert("RGB")
    r, g, b = rgb.split()
    darkest = ImageChops.darker(ImageChops.darker(r, g), b)
    near_white = darkest.point(lambda v: 255 if v >= 255 - WHITE_TOL else 0)
    w, h = near_white.size
    s = min(1.0, WORK_MAX / max(w, h))
    small = near_white
    if s < 1.0:
        k = 2 * math.ceil(1 / s) + 1  # engorda los trazos oscuros para que no se rompan
        small = near_white.filter(ImageFilter.MinFilter(k)).resize(
            (max(1, round(w * s)), max(1, round(h * s))), Image.NEAREST)
    framed = ImageOps.expand(small, border=1, fill=255)
    ImageDraw.floodfill(framed, (0, 0), 128)
    bg_small = framed.crop((1, 1, framed.width - 1, framed.height - 1)).point(
        lambda v: 255 if v == 128 else 0)
    if s < 1.0:
        bg_small = bg_small.resize((w, h), Image.NEAREST).filter(ImageFilter.MaxFilter(3))
    bg = ImageChops.multiply(bg_small, near_white)  # solo píxeles casi blancos
    fig = ImageChops.invert(bg)
    return fig.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.6))


# ---------------------------------------------------------------- celdas

def runs(profile, min_gap):
    """Tramos [a, b, masa] donde profile > 0, uniendo huecos < min_gap."""
    spans, start, gap, mass = [], None, 0, 0
    for i, v in enumerate(profile):
        if v:
            if start is None:
                start, mass = i, 0
            gap = 0
            mass += v
        elif start is not None:
            gap += 1
            if gap >= min_gap:
                spans.append([start, i - gap + 1, mass])
                start, gap = None, 0
    if start is not None:
        spans.append([start, len(profile) - gap, mass])
    if spans:
        big = max(m for _, _, m in spans)
        spans = [sp for sp in spans if sp[2] >= big * MIN_MASS_FRAC]
    return spans


def _place(spans, n, a0, b0):
    cw = (b0 - a0) / n
    cells = [[] for _ in range(n)]
    for sp in spans:
        i = min(n - 1, max(0, int(((sp[0] + sp[1]) / 2 - a0) / cw)))
        cells[i].append(sp)
    return cells, cw


def assign(spans, n, lo, hi, profile):
    """Reparte tramos en n celdas. Devuelve [(a, b) | None] * n.

    Si hay tantos tramos como celdas, van en orden. Si no, cada tramo va a la celda donde
    cae su centro (cuadrícula sobre el contenido o sobre la hoja entera, la que ocupe más
    celdas). Una celda vacía junto a un tramo que se mete en ella (sprites pegados) se
    rellena partiendo ese tramo por el valle de la proyección más cercano al límite.
    """
    if not spans:
        return [None] * n
    if len(spans) == n:
        return [(a, b) for a, b, _ in spans]
    a0, b0 = min(sp[0] for sp in spans), max(sp[1] for sp in spans)
    cand = [_place(spans, n, a0, b0), _place(spans, n, lo, hi)]
    (cells, cw), base = max(zip(cand, (a0, lo)), key=lambda t: sum(1 for c in t[0][0] if c))
    for i in range(n):
        if cells[i]:
            continue
        bound_l, bound_r = base + i * cw, base + (i + 1) * cw
        for j, edge in ((i - 1, bound_l), (i + 1, bound_r)):
            if not (0 <= j < n) or len(cells[j]) != 1:
                continue
            a, b, m = cells[j][0]
            inside = (b - edge) if j < i else (edge - a)
            if inside < 0.25 * cw:
                continue
            w = round(0.3 * cw)
            lo_x, hi_x = max(a + 1, round(edge) - w), min(b - 1, round(edge) + w)
            if hi_x <= lo_x:
                continue
            cut = min(range(lo_x, hi_x), key=lambda x: (profile[x], abs(x - edge)))
            left, right = [a, cut, m], [cut, b, m]
            cells[j] = [left] if j < i else [right]
            cells[i] = [right] if j < i else [left]
            break
    return [(min(c[0] for c in cs), max(c[1] for c in cs)) if cs else None for cs in cells]


def grid_boxes(mask, cols, rows):
    """bbox por celda en orden de lectura; None si la celda está vacía."""
    w, h = mask.size
    solid = mask.point(lambda v: 255 if v > 64 else 0)
    gap = max(4, round(MIN_GAP_FRAC * max(w, h)))
    _, ys = solid.getprojection()
    row_spans = assign(runs(ys, gap), rows, 0, h, ys)
    boxes = []
    for rs in row_spans:
        if rs is None:
            boxes += [None] * cols
            continue
        y0, y1 = rs
        band = solid.crop((0, y0, w, y1))
        # proyección con cuenta de píxeles por columna para encontrar valles
        xs = list(band.resize((w, 1), Image.BOX).getdata())
        xs_bool, _ = band.getprojection()
        for cs in assign(runs(xs_bool, gap), cols, 0, w, xs):
            if cs is None:
                boxes.append(None)
                continue
            x0, x1 = cs
            bb = band.crop((x0, 0, x1, y1 - y0)).getbbox()
            boxes.append((x0 + bb[0], y0 + bb[1], x0 + bb[2], y0 + bb[3]) if bb else None)
    return boxes


# ---------------------------------------------------------------- corte

def find_sheet(sheets_dir, sh):
    base = Path(sh["file"]).stem
    for ext in (".png", ".jpg", ".jpeg", ".webp"):
        p = sheets_dir / f"{base}{ext}"
        if p.exists():
            return p
    return None


def cut_sheet(sh, sheets_dir, out_dir, heights):
    path = find_sheet(sheets_dir, sh)
    if not path:
        return None
    cols, rows = sh["grid"]
    kind = sh["kind"]
    img = Image.open(path).convert("RGBA")
    mask = figure_mask(img)
    boxes = grid_boxes(mask, cols, rows)
    if kind in ALPHA_KINDS:
        img.putalpha(ImageChops.multiply(img.getchannel("A"), mask))

    anchor_h = None
    if kind == "character":
        i = next(k for k, c in enumerate(sh["cells"]) if c["name"] == sh["anchor"])
        if boxes[i]:  # alto del recorte, con su margin, igual que los sprites
            anchor_h = min(img.height, boxes[i][3] + PAD) - max(0, boxes[i][1] - PAD)
    ch_h = heights.get(sh.get("character"))

    entries, report = [], []
    for cell, box in zip(sh["cells"], boxes):
        name = cell["name"]
        if box is None:
            report.append((name, None, None))
            continue
        x0, y0, x1, y1 = box
        if kind == "background":
            crop = img.crop(box).convert("RGB")
        else:
            crop = img.crop((max(0, x0 - PAD), max(0, y0 - PAD),
                             min(img.width, x1 + PAD), min(img.height, y1 + PAD)))
        rel = None
        if anchor_h and ch_h:
            rel = round(crop.height / anchor_h * ch_h, 3)
        report.append((name, crop, rel))
        if name == "anchor":
            continue
        out = out_dir / f"{sh['prefix']}-{name}.png"
        crop.save(out)
        e = {"file": rel_path(out), "type": kind, "character": sh.get("character"),
             "pose": name, "width": crop.width, "height": crop.height, "sheet": sh["id"]}
        if kind == "character":
            e.update(char_height=ch_h, rel_height=rel, anchor_px=anchor_h)
        if cell.get("facing"):
            e["facing"] = cell["facing"]
        entries.append(e)

    missing = [n for n, c, _ in report if c is None]
    msg = f"  ✓ {sh['id']}: {len(entries)} sprites"
    if missing:
        msg = f"  ! {sh['id']}: {len(entries)} sprites; faltan {', '.join(missing)}"
    if kind == "character" and not anchor_h:
        msg += " (sin anchor: no hay rel_height)"
    print(msg)
    contact = contact_sheet(sh, report, out_dir / "_contact" / f"{sh['id']}.png")
    return entries, contact


def rel_path(p):
    try:
        return str(p.resolve().relative_to(ROOT))
    except ValueError:
        return str(p)


# ---------------------------------------------------------------- hoja de contacto

FONTS = [ROOT / "reels" / "01-tan-ge-anieyo" / "assets" / "fonts" / "PretendardVariable.ttf",
         Path("/System/Library/Fonts/Supplemental/Arial Unicode.ttf"),
         Path("/System/Library/Fonts/Supplemental/Arial.ttf")]


def font(size):
    for f in FONTS:
        if f.exists():
            try:
                return ImageFont.truetype(str(f), size)
            except OSError:
                pass
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def checker(w, h, s=12):
    im = Image.new("RGB", (w, h), (255, 255, 255))
    d = ImageDraw.Draw(im)
    for y in range(0, h, s):
        for x in range((y // s % 2) * s, w, 2 * s):
            d.rectangle((x, y, x + s - 1, y + s - 1), fill=(232, 232, 232))
    return im


def contact_sheet(sh, report, out):
    cols, rows = sh["grid"]
    kind = sh["kind"]
    cw, chh, lab = (180, 320, 34) if kind == "background" else (200, 230, 34)
    head = 40
    W, H = cols * cw, head + rows * (chh + lab)
    im = checker(W, H)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, head), fill=(58, 36, 24))
    d.text((10, 10), f"{sh['id']} · {sh['title']} · {cols}×{rows}", fill="white", font=font(18))
    # personajes: misma escala para todos (rel_height 1.0 = 90 % del alto de celda)
    unit = (chh - 16) / 1.1
    for i, (name, crop, rel) in enumerate(report):
        cx, cy = (i % cols) * cw, head + (i // cols) * (chh + lab)
        d.rectangle((cx, cy, cx + cw - 1, cy + chh + lab - 1), outline=(200, 190, 180))
        label = name + (f"  h={rel}" if rel is not None else "")
        if crop is None:
            d.line((cx + 10, cy + 10, cx + cw - 10, cy + chh - 10), fill=(220, 40, 40), width=5)
            d.line((cx + cw - 10, cy + 10, cx + 10, cy + chh - 10), fill=(220, 40, 40), width=5)
            d.text((cx + 6, cy + chh + 6), name + "  FALTA", fill=(200, 0, 0), font=font(15))
            continue
        if kind == "character" and rel:
            th = max(8, round(rel * unit))
            tw = max(1, round(crop.width * th / crop.height))
            if tw > cw - 8:
                tw, th = cw - 8, round((cw - 8) * crop.height / crop.width)
        else:
            sc = min((cw - 16) / crop.width, (chh - 16) / crop.height)
            tw, th = max(1, round(crop.width * sc)), max(1, round(crop.height * sc))
        t = crop.resize((tw, th), Image.LANCZOS)
        px, py = cx + (cw - tw) // 2, cy + chh - 8 - th
        if t.mode == "RGBA":
            im.paste(t, (px, py), t)
        else:
            im.paste(t, (px, py))
        if kind == "character":
            d.line((cx + 4, cy + chh - 8, cx + cw - 4, cy + chh - 8), fill=(240, 138, 36), width=2)
        col = (150, 150, 150) if name == "anchor" else (40, 30, 20)
        d.text((cx + 6, cy + chh + 6), label, fill=col, font=font(15))
    out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out)
    return out


def contact_all(paths, out):
    ims = [Image.open(p) for p in paths]
    if not ims:
        return
    W = max(i.width for i in ims)
    H = sum(i.height + 10 for i in ims)
    allim = Image.new("RGB", (W, H), (255, 250, 241))
    y = 0
    for i in ims:
        allim.paste(i, (0, y))
        y += i.height + 10
    allim.save(out)


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("sheets", nargs="*", help="ids de hoja (por defecto, todas las presentes)")
    ap.add_argument("--list", action="store_true", help="muestra el estado de cada hoja")
    ap.add_argument("--spec", type=Path, default=SPEC)
    ap.add_argument("--sheets-dir", type=Path, default=SHEETS)
    ap.add_argument("--out", type=Path, default=OUT)
    ap.add_argument("--manifest", type=Path, default=MANIFEST)
    a = ap.parse_args()

    sheets = load_spec(a.spec)
    ids = {s["id"] for s in sheets}
    unknown = set(a.sheets) - ids
    if unknown:
        raise SystemExit(f"Hojas desconocidas: {', '.join(sorted(unknown))}")

    if a.list:
        for s in sorted(sheets, key=lambda s: s["priority"]):
            p = find_sheet(a.sheets_dir, s)
            st = "falta" if not p else ("recortada" if (a.out / "_contact" / f"{s['id']}.png").exists() else "lista para recortar")
            print(f"  {s['priority']:>2} · ola {s['wave']} · {s['id']:<12} {s['grid'][0]}×{s['grid'][1]}  {st}")
        return

    try:  # aviso si el documento de prompts no está al día con sheets.json
        sys.path.insert(0, str(Path(__file__).parent))
        import sheets_doc
        if a.spec == SPEC and not sheets_doc.is_current():
            print("  aviso: PROMPT-sprite-sheets.md no coincide con sheets.json; "
                  "ejecuta python3 tools/sheets_doc.py")
    except Exception:
        pass

    a.out.mkdir(parents=True, exist_ok=True)
    heights = char_heights()
    data = json.loads(a.manifest.read_text()) if a.manifest.exists() else {}
    todo = [s for s in sheets if not a.sheets or s["id"] in a.sheets]
    new, done, contacts = [], set(), []
    for sh in todo:
        res = cut_sheet(sh, a.sheets_dir, a.out, heights)
        if res is None:
            if a.sheets:
                print(f"  - {sh['id']}: no existe {a.sheets_dir / sh['file']}")
            continue
        entries, contact = res
        new += entries
        done.add(sh["id"])
        contacts.append(contact)

    keep = [s for s in data.get("sprites", []) if s.get("sheet") not in done]
    data = {
        "_doc": "Generado por tools/cut_sheets.py desde assets/sprites/sheets.json. "
                "rel_height: alto del sprite en unidades de personaje (1.0 = Yuki/Rafa de pie). "
                "En escena: height = rel_height × U px, con U igual para todos los personajes del plano.",
        "characters": heights,
        "sprites": keep + new,
    }
    a.manifest.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    all_contacts = sorted((a.out / "_contact").glob("*.png")) if (a.out / "_contact").exists() else []
    all_contacts = [p for p in all_contacts if p.name != "_all.png"]
    if all_contacts:
        contact_all(all_contacts, a.out / "_contact" / "_all.png")
    print(f"sprites.json: {len(data['sprites'])} entradas · contacto: {rel_path(a.out / '_contact')}")


if __name__ == "__main__":
    main()
