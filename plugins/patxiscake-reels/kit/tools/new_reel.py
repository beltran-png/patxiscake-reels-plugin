#!/usr/bin/env python3
# Crea un reel nuevo en reels/<nombre> a partir de la plantilla.
# Uso (desde tu carpeta de trabajo):  python3 tools/new_reel.py 28-mi-reel ["Título corto"]
# Después: edita reels/28-mi-reel/build-scenes.py, y luego
#   cd reels/28-mi-reel && python3 build-scenes.py && python3 ../../tools/sync_assets.py . && node ../../tools/make-dialogue.mjs .
import json, os, shutil, sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if len(sys.argv) < 2:
    sys.exit("Uso: python3 tools/new_reel.py <nn-nombre> [título]")
name = sys.argv[1].strip("/")
title = sys.argv[2] if len(sys.argv) > 2 else name
dst = os.path.join(ROOT, "reels", name)
if os.path.exists(dst):
    sys.exit(f"✗ Ya existe {dst}")

tpl = os.path.join(ROOT, "template")
for d in ("compositions", "voice", "assets/fonts", "assets/sfx", "assets/voice"):
    os.makedirs(os.path.join(dst, d), exist_ok=True)
for f in ("hyperframes.json", "AGENTS.md", "CLAUDE.md"):
    shutil.copy2(os.path.join(tpl, f), dst)
shutil.copy2(os.path.join(tpl, "stage.html"), os.path.join(dst, "compositions/stage.html"))
for sub in ("fonts", "sfx"):
    src = os.path.join(ROOT, "assets", sub)
    for f in os.listdir(src):
        if not f.startswith("."):
            shutil.copy2(os.path.join(src, f), os.path.join(dst, "assets", sub, f))

json.dump({"id": name, "name": name, "createdAt": datetime.now(timezone.utc).isoformat()},
          open(os.path.join(dst, "meta.json"), "w"))
V = "hyperframes@0.10.34"
json.dump({"name": name, "private": True, "type": "module",
           "scripts": {"dev": f"npx --yes {V} preview", "check": f"npx --yes {V} check",
                       "render": f"npx --yes {V} render"}},
          open(os.path.join(dst, "package.json"), "w"), indent=2)

open(os.path.join(dst, "build-scenes.py"), "w").write(f'''# {title}
# Uso (desde esta carpeta):
#   python3 build-scenes.py && python3 ../../tools/sync_assets.py . && node ../../tools/make-dialogue.mjs .
# Modelo completo: examples/25-mitos/build-scenes.py (narrado) · examples/27-pachi-atrapado-ep2 (diálogo)
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools"))
from reel_kit import *

# (id, escena, subtítulo con *palabra clave*, lo que dice la voz, [(sfx, segundo_dentro_de_la_frase)])
make_cues(__file__, "{title}. Coreano pendiente de Hyunseo.", [
    ("c01", "hook", "*Gancho* aquí", "Gancho aquí", [("pop", 0), ("riser", 0.3)]),
    # … 15-17 frases en total (≥30 s), CTA al final:
    ("c14", "cta", "*12월 16일* 판매 오픈!", "십이월 십육일, 판매 오픈!", [("stamp", 0), ("sparkle", 0.25)]),
    ("c15", "cta", "*팔로우*하고 *프로필 링크*에서 만나요!", "팔로우하고, 프로필 링크에서 만나요!", [("pop", 0.05), ("pop", 0.4)]),
], stability=0.38, style=0.6)

S = {{}}
S["hook"] = dict(css="", body=f"""
    {{BG("cafe-a", 0.2)}}
    <div class="cam" id="ID-cam">
      {{img("h-sl", "sprites/prop-slice.png", 300, 700, 480)}}
    </div>
""", js="""
    pop("#h-sl", 0.1);
""")
S["cta"] = cta_scene("c14", "c15")

write_reel(__file__, S, "{title}")
''')
print(f"✓ {dst}\n  Edita build-scenes.py y sigue los pasos de su cabecera.")
