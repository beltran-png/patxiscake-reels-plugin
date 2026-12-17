#!/usr/bin/env python3
# Revisión COMPLETA de un render antes de entregarlo: todo el audio y todo el vídeo.
# Uso (desde patxis-reels/):  python3 tools/review_render.py renders/reel26-…_v2.mp4 [reels/26-…]
# Escribe en renders/_review/<nombre>/:
#   transcript.txt  — lo que se oye (whisper, coreano) con huecos > 0.3 s marcados; si se da la carpeta del reel,
#                     lo compara con el 'say' de cada cue de voice/cues.json
#   loudness.txt    — volumen (dBFS RMS) cada 0.5 s, con marcas de silencio y de picos
#   sheet-NN.jpg    — hojas de fotogramas cada 0.5 s (24 por hoja) con su tiempo, para mirarlas todas
import json, os, struct, subprocess, sys, math, difflib
from PIL import Image, ImageDraw

FF = os.path.expanduser("~/Library/Application Support/HyperFrames/runtimes/ffmpeg-darwin-arm64-9dd1cbbf09e1")
ffmpeg = os.path.join(FF, "ffmpeg") if os.path.exists(os.path.join(FF, "ffmpeg")) else "ffmpeg"
src = os.path.abspath(sys.argv[1])
reel = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else None
out = os.path.join(os.path.dirname(src), "_review", os.path.splitext(os.path.basename(src))[0])
os.makedirs(out, exist_ok=True)
env = dict(os.environ, PATH=FF + ":" + os.environ.get("PATH", ""))

# 1. audio: PCM mono 16 kHz → RMS cada 0.5 s
pcm = subprocess.run([ffmpeg, "-v", "error", "-i", src, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
n = len(pcm) // 2
samples = struct.unpack(f"<{n}h", pcm[: n * 2])
win = 8000
lines = []
for i in range(0, n, win):
    chunk = samples[i : i + win]
    rms = math.sqrt(sum(x * x for x in chunk) / max(1, len(chunk)))
    peak = max((abs(x) for x in chunk), default=0)
    db = 20 * math.log10(rms / 32768) if rms > 0 else -99
    pk = 20 * math.log10(peak / 32768) if peak > 0 else -99
    flag = "  ← silencio" if db < -45 else ("  ← pico" if pk > -1 else "")
    lines.append(f"{i / 16000:6.1f}s  rms {db:6.1f}  pico {pk:6.1f}  {'#' * max(0, int((db + 60) / 2))}{flag}")
open(os.path.join(out, "loudness.txt"), "w").write("\n".join(lines) + "\n")

# 2. transcripción
tdir = os.path.join(out, "_t")
os.makedirs(tdir, exist_ok=True)
subprocess.run(["npx", "--yes", "hyperframes@0.10.34", "transcribe", src, "-d", tdir, "-m", "small", "-l", "ko", "--json"],
               capture_output=True, env=env, check=True)
words = json.load(open(os.path.join(tdir, "transcript.json")))
words = words if isinstance(words, list) else words.get("words", [])
txt, prev = [], None
for w in words:
    if prev is not None and w["start"] - prev > 0.3:
        txt.append(f"  [hueco {w['start'] - prev:.2f} s]")
    txt.append(f"{w['start']:6.2f}  {w['text']}")
    prev = w["end"]
heard = "".join(w["text"] for w in words).replace(" ", "")
if reel:
    cues = json.load(open(os.path.join(reel, "voice/cues.json")))["cues"]
    said = "".join(c["say"] for c in cues)
    clean = lambda s: "".join(ch for ch in s if ch.isalnum())
    sm = difflib.SequenceMatcher(None, clean(said), clean(heard))
    txt.append(f"\nParecido guion/oído: {sm.ratio():.0%}")
    for op, a1, a2, b1, b2 in sm.get_opcodes():
        if op != "equal":
            txt.append(f"  guion «{clean(said)[a1:a2]}» → oído «{clean(heard)[b1:b2]}»")
open(os.path.join(out, "transcript.txt"), "w").write("\n".join(txt) + "\n")

# 3. fotogramas cada 0.5 s → hojas de 24 (6×4)
fdir = os.path.join(out, "_f")
os.makedirs(fdir, exist_ok=True)
for f in os.listdir(fdir):
    os.remove(os.path.join(fdir, f))
subprocess.run([ffmpeg, "-v", "error", "-i", src, "-vf", "fps=2,scale=270:480", os.path.join(fdir, "%04d.jpg")], check=True)
frames = sorted(os.listdir(fdir))
per = 24
for s in range(0, len(frames), per):
    sheet = Image.new("RGB", (6 * 270, 4 * 500), "#222")
    d = ImageDraw.Draw(sheet)
    for k, f in enumerate(frames[s : s + per]):
        im = Image.open(os.path.join(fdir, f))
        x, y = (k % 6) * 270, (k // 6) * 500
        sheet.paste(im, (x, y + 20))
        d.text((x + 6, y + 3), f"{(s + k) * 0.5:.1f}s", fill="#fff")
    sheet.save(os.path.join(out, f"sheet-{s // per + 1:02d}.jpg"), quality=82)
print(out)
print(f"{len(frames)} fotogramas, {math.ceil(len(frames) / per)} hojas")
