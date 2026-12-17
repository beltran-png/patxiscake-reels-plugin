#!/usr/bin/env python3
"""Genera la sección «Hojas» de PROMPT-sprite-sheets.md a partir de assets/sprites/sheets.json.

Solo reescribe lo que hay entre <!-- BEGIN:SHEETS --> y <!-- END:SHEETS -->; el resto del
documento (cómo usarlo, prompt maestro) se edita a mano.

Uso:  python3 tools/sheets_doc.py           regenera
      python3 tools/sheets_doc.py --check   sale con 1 si el documento no está al día
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC = ROOT / "assets" / "sprites" / "sheets.json"
DOC = ROOT / "PROMPT-sprite-sheets.md"
BEGIN, END = "<!-- BEGIN:SHEETS -->", "<!-- END:SHEETS -->"

WAVES = {
    1: "Ola 1 · antes del lanzamiento (16 dic): lo mínimo para que los reels actúen",
    2: "Ola 2 · campaña de Navidad y temas de origen y proceso",
    3: "Ola 3 · cuando haya cupo",
}

LAYOUT = {
    "character": "Layout: exactly {c} columns × {r} rows = {n} full-body sprites, evenly spaced, read left to right, top to bottom. Same scale in every cell; in each row the feet stand on one invisible line.",
    "face": "Layout: exactly {c} columns × {r} rows = {n} busts, evenly spaced, read left to right, top to bottom. Every head the same size.",
    "group": "Layout: exactly {c} columns × {r} rows = {n} separate group scenes, evenly spaced, read left to right, top to bottom. Wide white gaps between scenes; figures of one scene may touch each other but never the next scene.",
    "extra": "Layout: exactly {c} columns × {r} rows = {n} full-body characters, evenly spaced, read left to right, top to bottom. Same scale as the team; feet on one invisible line per row.",
    "prop": "Layout: exactly {c} columns × {r} rows = {n} objects, evenly spaced, each centred in its cell, read left to right, top to bottom.",
    "sticker": "Layout: exactly {c} columns × {r} rows = {n} stickers, evenly spaced, each centred in its cell, read left to right, top to bottom.",
    "background": "Layout: exactly {c} tall portrait 9:16 panels side by side, each filled edge to edge with its scene, with wide pure-white gutters between and around the panels.",
}

REMINDER = {
    "background": "Reminder: no people, no text, no letters or numbers on signs, no logos. Same marker style as the cast.",
    "default": "Reminder: plain pure white background, wide white gaps, nothing touching or cropped; no text, letters, numbers, logos, ground shadows or extra floating marks.",
}


def sheet_prompt(sh, cells):
    c, r = sh["grid"]
    lines = [f"SHEET {sh['id']}: {sh['intro']}",
             LAYOUT[sh["kind"]].format(c=c, r=r, n=c * r)]
    lines += [f"{i} {cell['prompt']}" for i, cell in enumerate(cells, 1)]
    lines.append(REMINDER.get(sh["kind"], REMINDER["default"]))
    return "\n".join(lines)


def render():
    data = json.loads(SPEC.read_text())
    sets = data.get("pose_sets", {})
    prefixes = data["prefixes"]
    sheets = sorted((s for s in data["sheets"] if s.get("status") != "hecha"),
                    key=lambda s: s["priority"])
    out = ["<!-- Generado por tools/sheets_doc.py desde assets/sprites/sheets.json. No editar a mano. -->", ""]
    out += ["| # | Ola | Hoja | Cuadrícula | Guardar como | Chat | Adjuntar (en orden) |",
            "| --- | --- | --- | --- | --- | --- | --- |"]
    for s in sheets:
        att = " + ".join(f"`{Path(a).name}`" for a in s["attach"]) or "—"
        out.append(f"| {s['priority']} | {s['wave']} | {s['title']} | {s['grid'][0]}×{s['grid'][1]} "
                   f"| `assets/sprites/{s['file']}` | {s['chat']} | {att} |")
    total = 0
    for wave in sorted({s["wave"] for s in sheets}):
        out += ["", f"## {WAVES.get(wave, f'Ola {wave}')}"]
        for s in (s for s in sheets if s["wave"] == wave):
            cells = s["cells"]
            if isinstance(cells, str):
                cells = sets[cells.lstrip("@")]
            prefix = prefixes[s["kind"]].format(character=s.get("character", ""))
            names = [f"{prefix}-{c['name']}" for c in cells if c["name"] != "anchor"]
            total += len(names)
            out += ["", f"### {s['priority']} · {s['title']} → `assets/sprites/{s['file']}`", ""]
            if s["attach"]:
                att = ", ".join(f"`{a}`" for a in s["attach"])
                out.append(f"- **Adjuntar:** {att}. Si solo te deja uno, el primero. "
                           f"Si ya están en el chat «{s['chat']}», no hace falta repetirlos.")
            out.append(f"- **Sprites ({len(names)}):** " + ", ".join(f"`{n}`" for n in names))
            if any(c["name"] == "anchor" for c in cells):
                out.append("- La celda 1 es la referencia de escala (anchor): no se guarda, "
                           "sirve para calcular la altura relativa.")
            out += ["", "```", sheet_prompt(s, cells), "```"]
    out += ["", f"Total: {len(sheets)} hojas nuevas, {total} sprites (más los 6 de la mascota v2)."]
    return "\n".join(out)


def build(doc_text):
    a, b = doc_text.index(BEGIN) + len(BEGIN), doc_text.index(END)
    return doc_text[:a] + "\n" + render() + "\n" + doc_text[b:]


def is_current():
    text = DOC.read_text()
    return build(text) == text


def main():
    text = DOC.read_text()
    new = build(text)
    if "--check" in sys.argv:
        ok = new == text
        print("PROMPT-sprite-sheets.md al día" if ok else "PROMPT-sprite-sheets.md desactualizado")
        sys.exit(0 if ok else 1)
    DOC.write_text(new)
    print("PROMPT-sprite-sheets.md regenerado")


if __name__ == "__main__":
    main()
