#!/usr/bin/env python3
# Copia al reel los recursos de la biblioteca (assets/) que usan su index.html y sus escenas.
# Cada reel es autónomo: HyperFrames solo ve lo que hay dentro de su carpeta.
# Uso:  python3 tools/sync_assets.py reels/28-mi-reel     (o "." desde la carpeta del reel)
import os, re, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
reel = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
files = [os.path.join(reel, "index.html")]
cdir = os.path.join(reel, "compositions")
if os.path.isdir(cdir):
    files += [os.path.join(cdir, f) for f in os.listdir(cdir) if f.endswith(".html")]

refs = set()
for f in files:
    if os.path.exists(f):
        refs |= set(re.findall(r"assets/([A-Za-z0-9_./-]+\.[A-Za-z0-9]+)", open(f, encoding="utf8").read()))

copied, missing = 0, []
for r in sorted(refs):
    if r.startswith("voice/"):
        continue  # la voz la genera make-dialogue.mjs
    dst = os.path.join(reel, "assets", r)
    if os.path.exists(dst):
        continue
    src = os.path.join(ROOT, "assets", r)
    if not os.path.exists(src):
        missing.append(r)
        continue
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(src, dst)
    copied += 1
print(f"✓ {copied} recursos copiados a {os.path.relpath(reel, ROOT)}/assets")
if missing:
    print("✗ No están en la biblioteca (créalos o cambia el nombre):\n  " + "\n  ".join(missing))
    sys.exit(1)
