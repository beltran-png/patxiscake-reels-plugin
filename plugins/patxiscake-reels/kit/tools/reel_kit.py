# Piezas comunes para los build-scenes.py de los reels narrados (08 en adelante).
# Cada reel: from reel_kit import *  →  define S[escena] = dict(css, body, js)  →  write_reel(__file__, S, "título")
# Zona segura: contenido en y 600–1560 (subtítulo en 250–550) y x 70–960.
import json, math, os, re

HEAD = """<template>
  <style>
    @font-face { font-family: "Pretendard"; src: url("assets/fonts/PretendardVariable.ttf"); font-weight: 100 900; }
    @font-face { font-family: "Gaegu"; src: url("assets/fonts/Gaegu-Bold.ttf"); font-weight: 700; }
    #root { position: absolute; inset: 0; overflow: hidden; font-family: "Gaegu", "Pretendard", sans-serif; color: #3a2418; }
    .cam { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    .vid { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }
    .mk { filter: url(#wob-ID); }
    .ch { position: absolute; width: 0; height: 0; }
    .ch .pose { position: absolute; bottom: 0; left: 0; translate: -50% 0; width: auto; opacity: 0; transform-origin: 50% 100%; }
    .ch .pose.on { opacity: 1; }
    .sp { position: absolute; display: block; }
    .stk, .badge, .bub {
      position: absolute; border: 5px solid #3a2418; font-family: "Gaegu", sans-serif; font-weight: 700; color: #3a2418;
      box-shadow: 6px 7px 0 rgba(58, 36, 24, 0.2);
      background-image: repeating-linear-gradient(-32deg, rgba(255,255,255,0.3) 0 4px, rgba(255,255,255,0) 4px 11px);
      -webkit-text-stroke: 1.4px #3a2418;
    }
    .stk { padding: 4px 30px 10px; border-radius: 22px 32px 18px 34px / 30px 18px 34px 22px; font-size: 64px; line-height: 1.05; white-space: nowrap; }
    .bub { background-color: #ffffff; padding: 8px 40px 16px; border-radius: 60px 70px 56px 72px / 70px 56px 72px 60px; font-size: 80px; line-height: 1.05; white-space: nowrap; }
    .bub::after { content: ""; position: absolute; left: 70px; bottom: -42px; width: 0; height: 0; border-left: 22px solid transparent; border-right: 22px solid transparent; border-top: 42px solid #3a2418; }
    .bub.r::after { left: auto; right: 70px; }
    .y { background-color: #ffe27a; } .p { background-color: #ffc4cf; } .m { background-color: #bfeccf; }
    .l { background-color: #d9c8f5; } .b { background-color: #bfe0f7; } .w { background-color: #ffffff; } .o { background-color: #ffcf9a; }
    .mark { position: absolute; font-family: "Gaegu", sans-serif; font-weight: 700; color: #e8432c; -webkit-text-stroke: 2px #3a2418; line-height: 1; }
    .big { position: absolute; font-family: "Gaegu", sans-serif; font-weight: 700; line-height: 1; color: #f08a24; -webkit-text-stroke: 5px #3a2418; white-space: nowrap; text-align: center; }
    .stamp { position: absolute; border: 9px solid #e8432c; color: #e8432c; font-family: "Gaegu", sans-serif; font-weight: 700; padding: 0 30px 8px; border-radius: 18px; line-height: 1.05; white-space: nowrap; background: rgba(255,250,241,0.92); }
    .ink { fill: none; stroke: #3a2418; stroke-width: 7; stroke-linecap: round; stroke-linejoin: round; }
    .red { fill: none; stroke: #e8432c; stroke-width: 9; stroke-linecap: round; stroke-linejoin: round; }
CSS
  </style>
  <div id="root" data-composition-id="ID" data-width="1080" data-height="1920" data-layout-allow-overflow data-layout-allow-overlap>
    <svg width="0" height="0" style="position: absolute" aria-hidden="true"><filter id="wob-ID" x="-6%" y="-6%" width="112%" height="112%"><feTurbulence id="wob-ID-t" type="fractalNoise" baseFrequency="0.03" numOctaves="2" seed="1" /><feDisplacementMap in="SourceGraphic" scale="4.5" xChannelSelector="R" yChannelSelector="G" /></filter></svg>
BODY
  </div>
  <script>
    /*CUES:START*/
    const T = {};
    const E = {};
    const D = 1;
    /*CUES:END*/
    const tl = gsap.timeline({ paused: true });
    const pop = (s, t, r = 0, d = 0.3) =>
      tl.fromTo(s, { scale: 0, rotation: r - 14, opacity: 0 }, { scale: 1, rotation: r, opacity: 1, duration: d, ease: "back.out(2.4)" }, t);
    const out = (s, t, d = 0.16) => tl.to(s, { scale: 0, opacity: 0, duration: d, ease: "back.in(2)" }, t);
    const loop = (s, t0, t1, from, to, per) => {
      if (t1 - t0 < 0.2) return;
      const n = Math.max(1, Math.round((t1 - t0) / per));
      tl.fromTo(s, from, { ...to, duration: (t1 - t0) / n, ease: "sine.inOut", yoyo: true, repeat: n - 1, immediateRender: false }, t0);
    };
    const sway = (s, t0, t1, amp = 3, per = 0.45) => loop(s, t0, t1, { rotation: -amp }, { rotation: amp }, per);
    const talk = (s, t0, t1, per = 0.15) => loop(s, t0, t1, { scaleY: 1, scaleX: 1 }, { scaleY: 0.955, scaleX: 1.03 }, per);
    const bob = (s, t0, t1, h = 10, per = 0.5) => loop(s, t0, t1, { y: 0 }, { y: -h }, per);
    const hop = (s, t, h = 50) => tl.fromTo(s, { y: 0 }, { y: -h, duration: 0.13, ease: "power2.out", yoyo: true, repeat: 1, immediateRender: false }, t);
    const shake = (s, t, a = 16, d = 0.36) => {
      const k = 8;
      for (let i = 0; i < k; i++) tl.to(s, { x: (i % 2 ? -a : a) * (1 - i / k), duration: d / k, ease: "none" }, t + (i * d) / k);
      tl.to(s, { x: 0, duration: 0.04 }, t + d);
    };
    const pose = (ch, name, t) => {
      tl.set(`#${ch} .pose`, { opacity: 0 }, t).set(`#${ch}-${name}`, { opacity: 1 }, t);
      tl.fromTo(`#${ch}`, { scaleY: 0.92, scaleX: 1.05 }, { scaleY: 1, scaleX: 1, duration: 0.2, ease: "back.out(3)", immediateRender: false }, t);
    };
    const upIn = (s, t, d = 0.26) => { tl.set(s, { opacity: 1 }, t); tl.fromTo(s, { y: 600 }, { y: 0, duration: d, ease: "back.out(1.7)", immediateRender: false }, t); };
    const sideIn = (s, t, dx = -600, d = 0.26) => { tl.set(s, { opacity: 1 }, t); tl.fromTo(s, { x: dx }, { x: 0, duration: d, ease: "back.out(1.6)", immediateRender: false }, t); };
    const cam = (t, s, px, py, d = 0.35, ease = "power3.out") =>
      tl.to("#ID-cam", { scale: s, x: 540 - px * s, y: 960 - py * s, duration: d, ease }, t);
    const stampIn = (s, t, r = -6) => tl.fromTo(s, { scale: 2.6, rotation: r - 18, opacity: 0 }, { scale: 1, rotation: r, opacity: 1, duration: 0.18, ease: "power4.in" }, t);
    const draw = (s, t, d = 0.35) => document.querySelectorAll(s).forEach((p) => {
      const L = p.getTotalLength();
      tl.set(p, { strokeDasharray: L, strokeDashoffset: L }, 0).set(p, { opacity: 1 }, t).to(p, { strokeDashoffset: 0, duration: d, ease: "power2.out" }, t);
    });
    const boil = () => { for (let i = 0, t = 0; t < D; i++, t = i / 8) tl.set("#wob-ID-t", { attr: { seed: 1 + (i % 6) } }, t); };
    const punch = (t = 0, k = 0.07) => tl.fromTo("#ID-cam", { scale: 1 + k, x: -540 * k, y: -960 * k }, { scale: 1, x: 0, y: 0, duration: 0.32, ease: "power3.out", immediateRender: false }, t);
    const whip = (s, t, dx = 1400, d = 0.22) => tl.to(s, { x: dx, rotation: dx > 0 ? 12 : -12, duration: d, ease: "power2.in" }, t);
    tl.set("#ID-cam", { transformOrigin: "0 0" }, 0);
    if (document.getElementById("ID-bg")) tl.fromTo("#ID-bg", { scale: 1.0, transformOrigin: "50% 60%" }, { scale: 1.09, duration: D, ease: "none" }, 0);
    boil();
JS
    window.__timelines["ID"] = tl;
  </script>
</template>
"""

# ---------------------------------------------------------------- piezas HTML
def ch(id_, x, y, poses, on=None, hidden=False):
    """poses: [(nombre, ruta_en_assets, alto_px)]; el contenedor marca los pies."""
    on = on or poses[0][0]
    imgs = "".join(f'<img class="pose{" on" if n == on else ""}" id="{id_}-{n}" src="assets/{src}" style="height: {h}px" alt="" />' for n, src, h in poses)
    return f'<div class="ch" id="{id_}" style="left: {x}px; top: {y}px{"; opacity: 0" if hidden else ""}">{imgs}</div>'

def P(n, h):  # Patxi
    return (n, f"sprites/patxi{'' if n == 'idle' else '-' + n}.png", h)

def C(n, h):  # mascota (porción con txapela)
    return (n, f"sprites/cake-{n}.png", h)

def F(who, n, h):  # amigos: yuki / marc / rafa ('idle' = cuerpo entero, 'bust-talk'…)
    return (n, f"sprites/{who}{'' if n == 'idle' else '-' + n}.png", h)

def stk(id_, col, text, x, y, fs=64, extra=""):
    return f'<div class="stk {col} mk" id="{id_}" style="left: {x}px; top: {y}px; font-size: {fs}px; opacity: 0;{extra}">{text}</div>'

def bub(id_, text, x, y, fs=80, right=False, col=""):
    return f'<div class="bub mk{" r" if right else ""}" id="{id_}" style="left: {x}px; top: {y}px; font-size: {fs}px; opacity: 0;{(" background-color: " + col) if col else ""}">{text}</div>'

def img(id_, src, x, y, w, extra=""):
    return f'<img class="sp" id="{id_}" src="assets/{src}" style="left: {x}px; top: {y}px; width: {w}px; opacity: 0;{extra}" alt="" />'

def big(id_, text, x, y, w, fs, col="#f08a24", extra=""):
    return f'<div class="big mk" id="{id_}" style="left: {x}px; top: {y}px; width: {w}px; font-size: {fs}px; color: {col}; opacity: 0;{extra}">{text}</div>'

def stamp(id_, text, x, y, fs=96, col="#e8432c"):
    return f'<div class="stamp" id="{id_}" style="left: {x}px; top: {y}px; font-size: {fs}px; border-color: {col}; color: {col}; opacity: 0">{text}</div>'

def BG(name, wash=0.2):
    return f'<img class="vid" id="ID-bg" src="assets/bg/{name}.jpg" alt="" /><div class="vid" style="background: linear-gradient(rgba(255,250,241,{wash + 0.15}) 0%, rgba(255,250,241,{wash}) 35%, rgba(255,250,241,{wash}) 100%)"></div>'

def svg(id_, vb, x, y, w, h, inner, extra=""):
    return f'<svg id="{id_}" class="mk" viewBox="{vb}" style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; opacity: 0;{extra}" data-layout-ignore>{inner}</svg>'

O_IN = '<circle cx="100" cy="100" r="72" fill="none" stroke="#3a2418" stroke-width="40"/><circle cx="100" cy="100" r="72" fill="none" stroke="#3a7fd0" stroke-width="26"/>'
X_IN = '<path d="M38 38 L 162 162 M162 38 L 38 162" stroke="#3a2418" stroke-width="44" stroke-linecap="round"/><path d="M38 38 L 162 162 M162 38 L 38 162" stroke="#e8432c" stroke-width="28" stroke-linecap="round"/>'
def O(id_, x, y, s=200): return svg(id_, "0 0 200 200", x, y, s, s, O_IN)
def X(id_, x, y, s=200): return svg(id_, "0 0 200 200", x, y, s, s, X_IN)

CROWN_IN = """<path d="M20 130 L 10 40 L 65 85 L 110 15 L 155 85 L 210 40 L 200 130 Z" fill="#ffd23f" stroke="#3a2418" stroke-width="8" stroke-linejoin="round"/>
  <circle cx="110" cy="95" r="13" fill="#e8432c" stroke="#3a2418" stroke-width="5"/><circle cx="55" cy="105" r="9" fill="#bfe0f7" stroke="#3a2418" stroke-width="4"/><circle cx="165" cy="105" r="9" fill="#6cc48a" stroke="#3a2418" stroke-width="4"/>"""
def crown(id_, x, y, w=220): return svg(id_, "0 0 220 150", x, y, w, w * 150 / 220, CROWN_IN)

def rays(id_, x, y, s=800):
    r = "".join(f'<path d="M400 400 L {400 + 560 * math.cos(a * 0.3927 - 0.08):.0f} {400 + 560 * math.sin(a * 0.3927 - 0.08):.0f} L {400 + 560 * math.cos(a * 0.3927 + 0.08):.0f} {400 + 560 * math.sin(a * 0.3927 + 0.08):.0f} Z" fill="#ffe27a"/>' for a in range(16))
    return (f'<svg id="{id_}" viewBox="0 0 800 800" style="position: absolute; left: {x}px; top: {y}px; width: {s}px; height: {s}px; opacity: 0" data-layout-ignore>'
            f'<defs><radialGradient id="{id_}-f"><stop offset="0" stop-color="#fff"/><stop offset="0.55" stop-color="#fff" stop-opacity="0.9"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
            f'<mask id="{id_}-m"><circle cx="400" cy="400" r="400" fill="url(#{id_}-f)"/></mask></defs>'
            f'<circle cx="400" cy="400" r="160" fill="#fff6c8" mask="url(#{id_}-m)"/><g mask="url(#{id_}-m)"><g id="{id_}-spin">{r}</g></g></svg>')

def rays_js(id_, t, t_end="D"):
    return f"""tl.to("#{id_}", {{ opacity: 0.85, duration: 0.2 }}, {t});
    tl.fromTo("#{id_}-spin", {{ rotation: 0, svgOrigin: "400 400" }}, {{ rotation: 40, duration: Math.max(0.3, {t_end} - ({t})), ease: "none", immediateRender: false }}, {t});"""

WHOLE_CAKE_IN = """<path d="M30 120 L 30 300 Q 230 380 430 300 L 430 120 Z" fill="#f7dfa0" stroke="#3a2418" stroke-width="8" stroke-linejoin="round"/>
  <path d="M30 150 Q 80 175 120 150 Q 170 185 220 158 Q 280 190 330 156 Q 380 180 430 150" fill="none" stroke="#b5732f" stroke-width="10" stroke-linecap="round" opacity="0.7"/>
  <ellipse cx="230" cy="120" rx="200" ry="70" fill="#b5732f" stroke="#3a2418" stroke-width="8"/>
  <ellipse cx="170" cy="105" rx="60" ry="18" fill="#d39a4e" opacity="0.8"/><ellipse cx="300" cy="135" rx="45" ry="14" fill="#8a5428" opacity="0.6"/>"""
def whole_cake(id_, x, y, w=460): return svg(id_, "0 0 460 380", x, y, w, w * 380 / 460, WHOLE_CAKE_IN)

# ---------------------------------------------------------------- CTA común (fecha + seguir + link)
def cta_scene(c_date, c_link):
    return dict(
css="""
    #ct-bg { position: absolute; inset: 0; background: #fff3c4; }
    #ct-date { position: absolute; left: 90px; top: 590px; width: 900px; text-align: center; font-family: "Gaegu"; font-weight: 700; font-size: 220px; line-height: 1; -webkit-text-stroke: 5px #3a2418; color: #f08a24; }
    #ct-sub { position: absolute; left: 140px; top: 830px; width: 800px; text-align: center; font-family: "Pretendard"; font-weight: 900; font-size: 62px; color: #3a2418; }
""",
body=f"""
    <div class="cam" id="cta-cam">
      <div id="ct-bg"></div>
      {rays("ct-rays", 140, 380, 800)}
      <div id="ct-date" class="mk">12.16</div>
      <div id="ct-sub">빠치즈케이크 판매 오픈</div>
      {img("ct-fol", "sprites/prop-follow.png", 110, 955, 300)}
      {stk("ct-link", "m", "프로필 링크 ↗", 470, 975, 70)}
      {ch("ct-pa", 290, 1570, [P("forced", 410), P("idle", 410)])}
      {ch("ct-ca", 760, 1570, [C("cheer", 380), C("point", 380)])}
    </div>
""",
js=f"""
    punch(0);
    tl.fromTo("#ct-date", {{ scale: 2.4, opacity: 0, rotation: -10 }}, {{ scale: 1, opacity: 1, rotation: -3, duration: 0.22, ease: "back.out(2)" }}, 0);
    {rays_js("ct-rays", 0.15)}
    pop("#ct-sub", 0.2, 0, 0.22);
    tl.fromTo("#ct-ca", {{ y: 600 }}, {{ y: 0, duration: 0.28, ease: "back.out(1.8)" }}, 0.1);
    tl.fromTo("#ct-pa", {{ y: 600 }}, {{ y: 0, duration: 0.28, ease: "back.out(1.8)" }}, 0.16);
    hop("#ct-ca", 0.7, 55); hop("#ct-pa", 0.85, 40);
    // {c_link}: seguir + link
    pop("#ct-fol", T.{c_link}, -5, 0.28);
    pop("#ct-link", T.{c_link} + 0.35, 3, 0.28);
    pose("ct-ca", "point", T.{c_link});
    tl.fromTo("#ct-fol", {{ scale: 1 }}, {{ scale: 1.08, duration: 0.3, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }}, T.{c_link} + 0.4);
    tl.fromTo("#ct-link", {{ y: 0 }}, {{ y: -12, duration: 0.3, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }}, T.{c_link} + 0.6);
    sway("#ct-pa", 1.0, D, 3, 0.4);
""")

# ---------------------------------------------------------------- escritura
def write_reel(file_, S, title):
    here = os.path.dirname(os.path.abspath(file_))
    def keep_cues(old, html):
        m = re.search(r"/\*CUES:START[\s\S]*?/\*CUES:END\*/", old)
        return re.sub(r"/\*CUES:START[\s\S]*?/\*CUES:END\*/", lambda _: m.group(0), html) if m else html
    for sid, s in S.items():
        f = os.path.join(here, "compositions", f"{sid}.html")
        old = open(f).read() if os.path.exists(f) else ""
        html = HEAD.replace("CSS", s["css"].strip("\n")).replace("BODY", s["body"].strip("\n")).replace("JS", s["js"].strip("\n")).replace("ID", sid)
        open(f, "w").write(keep_cues(old, html))
    cues = json.load(open(os.path.join(here, "voice/cues.json")))["cues"]
    def em(t):
        return re.sub(r"\*(.+?)\*", lambda m: "<em>" + m.group(1).replace(" ", "&nbsp;") + "</em>", t)
    capf = os.path.join(here, "compositions/captions.html")
    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../template/captions.html")).read()
    head, rest = src.split('<div id="root"', 1)
    script = rest[rest.index("  <script>"):]
    groups = "\n".join(f'    <div id="{c["id"]}" class="cap clip" data-start="0" data-duration="1" data-track-index="2">\n      <span id="{c["id"]}-in" class="cap-in">{em(c["text"])}</span>\n    </div>' for c in cues)
    open(capf, "w").write(head + '<div id="root" data-composition-id="captions" data-width="1080" data-height="1920">\n' + groups + "\n  </div>\n" + script)
    hosts = ""
    for sid in dict.fromkeys(c["scene"] for c in cues):
        hosts += f'      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html"\n        data-start="0" data-duration="1" data-track-index="1" data-track-kind="graphics"\n        data-width="1080" data-height="1920" style="z-index: 2"></div>\n'
    open(os.path.join(here, "index.html"), "w").write(f"""<!doctype html>
<html lang="ko">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <!-- {title} · narradora Aria · coreano pendiente de Hyunseo -->
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #fffaf1; }}
      #root {{ position: relative; width: 100%; height: 100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="1" data-width="1080" data-height="1920">
      <div id="stage" data-composition-id="stage" data-composition-src="compositions/stage.html"
        data-start="0" data-duration="1" data-track-index="0" data-track-kind="graphics"
        data-width="1080" data-height="1920" style="z-index: 1"></div>

      <!-- Escenas (tiempos: node ../../tools/make-dialogue.mjs .) -->
{hosts}
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html"
        data-start="0" data-duration="1" data-track-index="2" data-track-kind="captions"
        data-width="1080" data-height="1920" style="z-index: 10"></div>

      <!-- VOICE:START -->
      <!-- VOICE:END -->
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
""")
    print("ok", list(S))

SFX_VOL = {"pop": 0.45, "boing": 0.5, "whoosh-short": 0.45, "whoosh": 0.45, "sparkle": 0.45, "ding": 0.55, "stamp": 0.6,
           "drum": 0.55, "riser": 0.6, "trombone": 0.45, "bell": 0.6, "scratch": 0.5, "scribble-1": 0.5, "blip": 0.5,
           "buzz": 0.5, "tick": 0.5, "plane": 0.5, "plane2": 0.5, "ring": 0.5, "scratch2": 0.5}

def make_cues(file_, note, cues, stability=0.45, style=0.45):
    """cues: [(id, scene, text, say, sfx)]  — narradora Aria, una sola toma, ritmo del reel 07."""
    here = os.path.dirname(os.path.abspath(file_))
    data = {"_nota": note,
            "speakers": {"narr": {"name": "Narradora · Aria", "voice_id": "O2KReOFLpoR65nz6C9Se", "speed": 1.1, "stability": stability, "style": style}},
            "single_take": True, "max_gap": 0.24, "atempo": 1.12, "gap": 0.2, "tail": 1.2, "sfx_volume": SFX_VOL,
            "cues": [{"id": i, "scene": s, "who": "narr", "text": t, "say": y, "sfx": [list(x) for x in fx]} for i, s, t, y, fx in cues]}
    json.dump(data, open(os.path.join(here, "voice/cues.json"), "w"), ensure_ascii=False, indent=2)


# ---------------------------------------------------------------- dibujos extra (lote 12–15)
def gift(id_, x, y, w=120, col="#e8432c", rib="#ffd23f"):
    inner = (f'<rect x="10" y="40" width="100" height="74" rx="8" fill="{col}" stroke="#3a2418" stroke-width="6"/>'
             f'<rect x="4" y="26" width="112" height="22" rx="6" fill="{col}" stroke="#3a2418" stroke-width="6"/>'
             f'<rect x="52" y="26" width="16" height="88" fill="{rib}" stroke="#3a2418" stroke-width="4"/>'
             f'<path d="M60 26 Q 30 0 26 18 Q 26 30 60 26 Q 90 0 94 18 Q 94 30 60 26 Z" fill="{rib}" stroke="#3a2418" stroke-width="5"/>')
    return svg(id_, "0 0 120 120", x, y, w, w, inner)

FLAGS = {
    "es": '<rect x="6" y="6" width="288" height="188" fill="#e8432c"/><rect x="6" y="53" width="288" height="94" fill="#ffd23f"/>',
    "fr": '<rect x="6" y="6" width="96" height="188" fill="#3a7fd0"/><rect x="102" y="6" width="96" height="188" fill="#fff"/><rect x="198" y="6" width="96" height="188" fill="#e8432c"/>',
    "it": '<rect x="6" y="6" width="96" height="188" fill="#4caf6a"/><rect x="102" y="6" width="96" height="188" fill="#fff"/><rect x="198" y="6" width="96" height="188" fill="#e8432c"/>',
    "jp": '<rect x="6" y="6" width="288" height="188" fill="#fff"/><circle cx="150" cy="100" r="56" fill="#e8432c"/>',
    "us": '<rect x="6" y="6" width="288" height="188" fill="#fff"/>' + "".join(f'<rect x="6" y="{6 + i * 29}" width="288" height="14.5" fill="#e8432c"/>' for i in range(7)) + '<rect x="6" y="6" width="130" height="102" fill="#3a5fb0"/>',
    "kr": '<rect x="6" y="6" width="288" height="188" fill="#fff"/><circle cx="150" cy="100" r="50" fill="#e8432c"/><path d="M100 100 A 50 50 0 0 0 200 100 A 25 25 0 0 0 150 100 A 25 25 0 0 1 100 100 Z" fill="#3a5fb0"/>',
}
def flag(id_, code, x, y, w=240):
    return svg(id_, "0 0 300 200", x, y, w, w * 2 / 3, FLAGS[code] + '<rect x="6" y="6" width="288" height="188" rx="14" fill="none" stroke="#3a2418" stroke-width="10"/>')

def clock_svg(id_, x, y, w=420, col="#ffffff"):
    ticks = "".join(f'<path d="M{200 + 150 * math.sin(i * math.pi / 6):.1f} {200 - 150 * math.cos(i * math.pi / 6):.1f} L {200 + 172 * math.sin(i * math.pi / 6):.1f} {200 - 172 * math.cos(i * math.pi / 6):.1f}" stroke="#3a2418" stroke-width="{12 if i % 3 == 0 else 7}" stroke-linecap="round"/>' for i in range(12))
    inner = (f'<circle cx="200" cy="200" r="190" fill="{col}" stroke="#3a2418" stroke-width="12"/>{ticks}'
             f'<g id="{id_}-h"><path d="M200 200 L 200 110" stroke="#3a2418" stroke-width="18" stroke-linecap="round"/></g>'
             f'<g id="{id_}-m"><path d="M200 200 L 200 60" stroke="#e8432c" stroke-width="11" stroke-linecap="round"/></g>'
             f'<circle cx="200" cy="200" r="16" fill="#3a2418"/>')
    return svg(id_, "0 0 400 400", x, y, w, w, inner)

def clock_to(id_, t, hour, d=0.5, minute=0):
    """mueve las agujas hasta la hora dada (vuelta completa del minutero por hora avanzada)."""
    return (f'tl.to("#{id_}-h", {{ rotation: {hour * 30 + minute * 0.5}, svgOrigin: "200 200", duration: {d}, ease: "power2.inOut" }}, {t});'
            f'tl.to("#{id_}-m", {{ rotation: {hour * 360 + minute * 6}, svgOrigin: "200 200", duration: {d}, ease: "power2.inOut" }}, {t});')

NOTE_IN = '<path d="M30 80 L 30 16 L 70 8 L 70 70" fill="none" stroke="#3a2418" stroke-width="8" stroke-linejoin="round"/><ellipse cx="22" cy="82" rx="16" ry="12" fill="#3a2418"/><ellipse cx="62" cy="72" rx="16" ry="12" fill="#3a2418"/>'
def note(id_, x, y, w=80): return svg(id_, "0 0 90 100", x, y, w, w * 100 / 90, NOTE_IN)

MOON_IN = '<path d="M120 20 A 90 90 0 1 0 190 140 A 70 70 0 1 1 120 20 Z" fill="#ffe27a" stroke="#3a2418" stroke-width="8" stroke-linejoin="round"/>'
def moon(id_, x, y, w=180): return svg(id_, "0 0 210 210", x, y, w, w, MOON_IN)


# ---------------------------------------------------------------- dibujos extra (lote 16–25)
INK = 'stroke="#3a2418" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"'

def _d(name, vb, inner):
    """registra un dibujo: devuelve f(id, x, y, w) con alto proporcional al viewBox."""
    _, _, vw, vh = map(float, vb.split())
    def f(id_, x, y, w=None, extra=""):
        w = w or vw
        return svg(id_, vb, x, y, w, w * vh / vw, inner.replace("$", id_), extra)
    f.__name__ = name
    return f

knife = _d("knife", "0 0 420 110", f"""
  <path d="M20 70 Q 120 22 270 30 L 270 78 L 30 82 Z" fill="#e9eef2" {INK}/>
  <path d="M60 60 Q 150 40 250 42" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity="0.9"/>
  <rect x="268" y="34" width="140" height="44" rx="16" fill="#8a5428" {INK}/>
  <circle cx="310" cy="56" r="6" fill="#ffe27a"/><circle cx="360" cy="56" r="6" fill="#ffe27a"/>""")

oven = _d("oven", "0 0 420 400", f"""
  <rect x="14" y="14" width="392" height="372" rx="26" fill="#e7e2da" {INK}/>
  <rect x="14" y="14" width="392" height="70" rx="26" fill="#cfc6b8" {INK}/>
  <circle cx="80" cy="49" r="17" fill="#fff" {INK}/><circle cx="140" cy="49" r="17" fill="#fff" {INK}/>
  <rect x="250" y="34" width="120" height="30" rx="8" fill="#3a2418"/>
  <text id="$-t" x="310" y="59" text-anchor="middle" font-family="Gaegu" font-weight="700" font-size="30" fill="#ff8a3d">ON</text>
  <rect x="50" y="118" width="320" height="230" rx="18" fill="#3a2418" {INK}/>
  <rect id="$-glow" x="62" y="130" width="296" height="206" rx="12" fill="#ff8a3d" opacity="0.15"/>
  <path d="M70 300 L 350 300" stroke="#9a8b78" stroke-width="6"/>""")

thermo = _d("thermo", "0 0 120 420", f"""
  <rect x="38" y="16" width="44" height="320" rx="22" fill="#ffffff" {INK}/>
  <circle cx="60" cy="360" r="46" fill="#e8432c" {INK}/>
  <rect id="$-hg" x="50" y="60" width="20" height="290" rx="10" fill="#e8432c"/>
  <path d="M82 90 L 100 90 M82 150 L 100 150 M82 210 L 100 210 M82 270 L 100 270" stroke="#3a2418" stroke-width="6" stroke-linecap="round"/>""")

cheese_block = _d("cheese_block", "0 0 240 170", f"""
  <path d="M20 60 L 120 20 L 220 60 L 220 130 L 120 160 L 20 130 Z" fill="#cfe2f3" {INK}/>
  <path d="M20 60 L 120 95 L 220 60 M120 95 L 120 160" fill="none" {INK}/>
  <path d="M40 90 L 100 112" stroke="#ffffff" stroke-width="10" stroke-linecap="round"/>
  <text x="168" y="125" text-anchor="middle" font-family="Gaegu" font-weight="700" font-size="34" fill="#3a5fb0">CHEESE</text>""")

egg = _d("egg", "0 0 140 180", f"""
  <path d="M70 12 C 120 12 132 100 128 120 C 122 160 98 170 70 170 C 42 170 18 160 12 120 C 8 100 20 12 70 12 Z" fill="#fff3df" {INK}/>
  <ellipse cx="48" cy="60" rx="10" ry="18" fill="#ffffff"/>""")

sugar = _d("sugar", "0 0 180 230", f"""
  <path d="M30 40 L 150 40 L 162 214 L 18 214 Z" fill="#ffffff" {INK}/>
  <path d="M30 40 L 50 14 L 70 40 L 90 14 L 110 40 L 130 14 L 150 40" fill="#ffffff" {INK}/>
  <text x="90" y="140" text-anchor="middle" font-family="Gaegu" font-weight="700" font-size="46" fill="#e8432c">설탕</text>""")

cream = _d("cream", "0 0 160 250", f"""
  <path d="M30 70 L 80 20 L 130 70 L 130 234 L 30 234 Z" fill="#ffffff" {INK}/>
  <path d="M30 70 L 130 70" {INK}/><rect x="66" y="4" width="28" height="22" rx="4" fill="#3a7fd0" {INK}/>
  <rect x="30" y="120" width="100" height="60" fill="#bfe0f7"/>
  <text x="80" y="162" text-anchor="middle" font-family="Gaegu" font-weight="700" font-size="34" fill="#3a2418">생크림</text>""")

flour = _d("flour", "0 0 180 230", f"""
  <path d="M26 30 Q 90 12 154 30 L 164 214 L 16 214 Z" fill="#f4e6c8" {INK}/>
  <path d="M40 60 Q 90 50 140 60" fill="none" stroke="#c9a96b" stroke-width="6"/>
  <text x="90" y="150" text-anchor="middle" font-family="Gaegu" font-weight="700" font-size="40" fill="#8a5428">밀가루</text>""")

fridge = _d("fridge", "0 0 280 460", f"""
  <rect x="14" y="14" width="252" height="432" rx="26" fill="#dff1fb" {INK}/>
  <path d="M14 170 L 266 170" {INK}/>
  <rect x="222" y="60" width="16" height="70" rx="8" fill="#9aa4ad" {INK}/><rect x="222" y="210" width="16" height="110" rx="8" fill="#9aa4ad" {INK}/>
  <path d="M60 220 L 60 260 M40 240 L 80 240 M46 226 L 74 254 M74 226 L 46 254" stroke="#3a7fd0" stroke-width="6" stroke-linecap="round"/>""")

cup = _d("cup", "0 0 230 210", f"""
  <path d="M30 50 L 170 50 L 158 180 Q 100 200 42 180 Z" fill="#ffffff" {INK}/>
  <path d="M168 80 Q 220 82 212 120 Q 204 150 160 146" fill="none" {INK}/>
  <ellipse cx="100" cy="52" rx="70" ry="14" fill="#5a3418" {INK}/>
  <path d="M75 30 Q 60 15 78 2 M110 30 Q 95 15 113 2" fill="none" stroke="#b9a58e" stroke-width="6" stroke-linecap="round"/>""")

wine = _d("wine", "0 0 160 300", f"""
  <path d="M30 20 L 130 20 Q 140 120 80 150 Q 20 120 30 20 Z" fill="#ffffff" {INK}/>
  <path d="M34 70 L 126 70 Q 124 124 80 140 Q 36 124 34 70 Z" fill="#a8452c"/>
  <path d="M80 150 L 80 260 M40 270 L 120 270" {INK}/>""")

soju = _d("soju", "0 0 120 330", f"""
  <path d="M42 20 L 78 20 L 80 90 Q 108 110 108 150 L 108 306 Q 60 320 12 306 L 12 150 Q 12 110 40 90 Z" fill="#6cc48a" {INK}/>
  <rect x="40" y="6" width="40" height="22" rx="5" fill="#3a7fd0" {INK}/>
  <rect x="18" y="170" width="84" height="80" rx="6" fill="#ffffff" stroke="#3a2418" stroke-width="5"/>
  <path d="M34 60 L 34 290" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity="0.6"/>""")

teacup = _d("teacup", "0 0 230 170", f"""
  <path d="M30 30 L 170 30 Q 168 140 100 150 Q 32 140 30 30 Z" fill="#ffc4cf" {INK}/>
  <path d="M168 50 Q 218 52 210 90 Q 202 118 160 112" fill="none" {INK}/>
  <ellipse cx="100" cy="32" rx="70" ry="12" fill="#c98a4a" {INK}/>
  <path d="M10 160 L 200 160" {INK}/>""")

def calendar(id_, x, y, w=320, day="16", mon="12월", col="#e8432c"):
    inner = (f'<rect x="12" y="30" width="296" height="300" rx="22" fill="#ffffff" {INK}/>'
             f'<path d="M12 52 Q 12 30 34 30 L 286 30 Q 308 30 308 52 L 308 110 L 12 110 Z" fill="{col}" {INK}/>'
             f'<rect x="70" y="8" width="20" height="50" rx="8" fill="#9aa4ad" {INK}/><rect x="230" y="8" width="20" height="50" rx="8" fill="#9aa4ad" {INK}/>'
             f'<text x="160" y="94" text-anchor="middle" font-family="Gaegu" font-weight="700" font-size="56" fill="#ffffff">{mon}</text>'
             f'<text x="160" y="280" text-anchor="middle" font-family="Gaegu" font-weight="700" font-size="170" fill="#3a2418">{day}</text>')
    return svg(id_, "0 0 320 340", x, y, w, w * 340 / 320, inner)

box = _d("box", "0 0 360 280", f"""
  <path d="M20 90 L 180 40 L 340 90 L 340 230 L 180 272 L 20 230 Z" fill="#2b2521" {INK}/>
  <path d="M20 90 L 180 135 L 340 90 M180 135 L 180 272" fill="none" stroke="#5c524a" stroke-width="6"/>
  <text x="96" y="210" text-anchor="middle" font-family="Gaegu" font-weight="700" font-size="40" fill="#ffe27a" transform="rotate(14 96 200)">PATXIS</text>
  <path d="M180 40 L 180 135" stroke="#ffd23f" stroke-width="10"/>""")

snow = _d("snow", "0 0 160 160", """
  <g stroke="#3a2418" stroke-width="16" stroke-linecap="round"><path d="M80 12 L 80 148 M21 46 L 139 114 M21 114 L 139 46"/></g>
  <g stroke="#7cc4ef" stroke-width="9" stroke-linecap="round"><path d="M80 12 L 80 148 M21 46 L 139 114 M21 114 L 139 46"/></g>""")

heart = _d("heart", "0 0 160 150", f"""<path d="M80 140 C 10 90 4 50 24 28 C 44 6 72 14 80 38 C 88 14 116 6 136 28 C 156 50 150 90 80 140 Z" fill="#ff7a8a" {INK}/>""")

check = _d("check", "0 0 200 200", """<path d="M30 105 L 82 155 L 172 45" fill="none" stroke="#3a2418" stroke-width="44" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M30 105 L 82 155 L 172 45" fill="none" stroke="#4caf6a" stroke-width="28" stroke-linecap="round" stroke-linejoin="round"/>""")

marsh = _d("marsh", "0 0 360 160", f"""
  <path d="M140 80 L 350 80" stroke="#a8743e" stroke-width="14" stroke-linecap="round"/>
  <rect id="$-m" x="20" y="30" width="130" height="100" rx="34" fill="#fff8ec" {INK}/>
  <path id="$-tan" d="M24 64 Q 20 30 60 30 L 110 30 Q 150 30 146 64 Q 120 54 90 66 Q 56 52 24 64 Z" fill="#c98a4a" opacity="0"/>""")

microwave = _d("microwave", "0 0 400 260", f"""
  <rect x="14" y="14" width="372" height="232" rx="22" fill="#e7e2da" {INK}/>
  <rect x="40" y="44" width="230" height="170" rx="14" fill="#3a2418"/>
  <rect id="$-glow" x="50" y="54" width="210" height="150" rx="10" fill="#ffe27a" opacity="0.2"/>
  <rect x="294" y="50" width="70" height="40" rx="6" fill="#3a2418"/><circle cx="329" cy="140" r="20" fill="#fff" {INK}/><circle cx="329" cy="196" r="20" fill="#fff" {INK}/>""")

biscuit = _d("biscuit", "0 0 260 120", f"""
  <path d="M10 40 Q 130 10 250 40 L 250 90 Q 130 120 10 90 Z" fill="#d9a35a" {INK}/>
  <circle cx="60" cy="62" r="6" fill="#8a5428"/><circle cx="130" cy="56" r="6" fill="#8a5428"/><circle cx="200" cy="62" r="6" fill="#8a5428"/>""")

parchment = _d("parchment", "0 0 300 220", f"""
  <path d="M20 40 L 60 20 L 100 44 L 150 16 L 200 42 L 240 20 L 280 40 L 270 200 L 30 200 Z" fill="#fbf3e2" {INK}/>
  <path d="M60 20 L 70 200 M150 16 L 150 200 M240 20 L 230 200" stroke="#e6d6bf" stroke-width="6"/>""")

truck = _d("truck", "0 0 460 260", f"""
  <rect x="14" y="40" width="270" height="160" rx="14" fill="#ffffff" {INK}/>
  <path d="M284 90 L 380 90 L 440 150 L 440 200 L 284 200 Z" fill="#ffcf9a" {INK}/>
  <path d="M300 104 L 370 104 L 412 148 L 300 148 Z" fill="#bfe0f7" {INK}/>
  <circle cx="90" cy="210" r="34" fill="#3a2418"/><circle cx="90" cy="210" r="13" fill="#ccc"/>
  <circle cx="370" cy="210" r="34" fill="#3a2418"/><circle cx="370" cy="210" r="13" fill="#ccc"/>
  <text x="150" y="140" text-anchor="middle" font-family="Gaegu" font-weight="700" font-size="54" fill="#f08a24">택배</text>""")

house = _d("house", "0 0 360 380", f"""
  <path d="M30 170 L 180 30 L 330 170" fill="#e8432c" {INK}/>
  <rect x="56" y="160" width="248" height="200" fill="#fff3df" {INK}/>
  <rect x="140" y="230" width="84" height="130" rx="8" fill="#8a5428" {INK}/>
  <circle cx="208" cy="300" r="7" fill="#ffd23f"/>
  <rect x="74" y="190" width="50" height="50" fill="#bfe0f7" {INK}/><rect x="236" y="190" width="50" height="50" fill="#bfe0f7" {INK}/>""")

txapela = _d("txapela", "0 0 300 150", f"""
  <path d="M20 110 Q 30 30 150 26 Q 270 30 280 110 Q 150 140 20 110 Z" fill="#2b2b3a" {INK}/>
  <path d="M150 26 L 156 6" {INK}/><path d="M60 72 Q 110 52 170 50" fill="none" stroke="#5a5a72" stroke-width="7" stroke-linecap="round"/>""")

pintxo = _d("pintxo", "0 0 260 240", f"""
  <path d="M130 10 L 130 120" stroke="#a8743e" stroke-width="8" stroke-linecap="round"/>
  <ellipse cx="130" cy="96" rx="70" ry="26" fill="#e8432c" {INK}/>
  <path d="M60 120 Q 130 100 200 120 L 196 140 Q 130 124 64 140 Z" fill="#6cc48a" {INK}/>
  <path d="M24 150 Q 130 120 236 150 L 230 210 Q 130 236 30 210 Z" fill="#e6b871" {INK}/>
  <circle cx="90" cy="180" r="5" fill="#b5732f"/><circle cx="160" cy="186" r="5" fill="#b5732f"/>""")

hills = _d("hills", "0 0 900 360", f"""
  <path d="M0 300 Q 120 40 300 150 Q 450 20 600 150 Q 780 40 900 300 Z" fill="#8fcf9a" {INK}/>
  <path d="M220 300 Q 450 190 680 300 Z" fill="#cfe9c4" {INK}/>
  <rect x="380" y="200" width="40" height="70" fill="#fff3df" {INK}/><rect x="440" y="180" width="44" height="90" fill="#ffcf9a" {INK}/><rect x="500" y="210" width="36" height="60" fill="#fff3df" {INK}/>""")

def section(id_, x, y, w=620):
    """corte de porción: arriba marroncita, borde dorado, interior crema. ids: -top -edge -in"""
    inner = (f'<path id="{id_}-in" d="M30 110 L 470 110 L 470 300 L 30 300 Z" fill="#fbe6b0" {INK}/>'
             f'<path id="{id_}-flow" d="M120 300 Q 160 260 230 270 Q 300 280 340 300 Z" fill="#fff2c8" opacity="0.9"/>'
             f'<path id="{id_}-edge" d="M30 110 L 30 300 L 70 300 L 70 120 Z" fill="#d9a35a"/>'
             f'<path id="{id_}-top" d="M24 112 Q 60 70 130 86 Q 200 56 270 84 Q 340 60 410 86 Q 460 78 476 112 L 476 132 Q 250 150 24 132 Z" fill="#9a5f2a" {INK}/>'
             f'<path d="M80 96 Q 130 84 170 96 M300 88 Q 340 78 380 92" fill="none" stroke="#c98a4a" stroke-width="8" stroke-linecap="round"/>')
    return svg(id_, "0 0 500 330", x, y, w, w * 330 / 500, inner)

def number_roll(id_, x, y, w, fs, nums, col="#f08a24"):
    """columna de números apilados para 'rodar' un contador: anima y de -(n)*fs."""
    items = "".join(f'<div style="height: {fs}px; line-height: {fs}px">{n}</div>' for n in nums)
    return (f'<div id="{id_}" style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {fs}px; overflow: hidden; opacity: 0" data-layout-ignore>'
            f'<div id="{id_}-col" class="big" style="position: absolute; left: 0; top: 0; width: {w}px; font-size: {fs * 0.9:.0f}px; color: {col}">{items}</div></div>')

STAR_IN = '<path d="M60 6 L 76 42 L 114 46 L 85 72 L 94 110 L 60 90 L 26 110 L 35 72 L 6 46 L 44 42 Z" fill="#ffd23f" stroke="#3a2418" stroke-width="7" stroke-linejoin="round"/>'
def star(id_, x, y, w=110): return svg(id_, "0 0 120 120", x, y, w, w, STAR_IN)
