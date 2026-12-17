# Reel 26 · «서울 치즈케이크 vs 원조» — v2. Habla Marc (se presenta: «¡Hola!», es de España) y a ratos la tartita.
# Sigue el tema del reel 03 sin decir que es una segunda parte. Diferencias: tamaño, toppings, dónde se come.
# v2 (14 dic 2026): apertura corta, 3.ª diferencia nueva (lugar en vez de temperatura, que pisaba el reel 03),
# subtítulos con etiqueta por personaje, fondo partido Seúl | España en las comparaciones, Marc animado por código
# (mordisco, inclinarse hacia el lado del que habla, sorpresa) y tomas unidas por personaje ("runs").
# Respeto a los cafés coreanos, sin marcas. Tarta siempre marroncita.
# Uso (desde esta carpeta): python3 build-scenes.py && node ../../tools/make-dialogue.mjs .
import sys, os, json, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools"))
from reel_kit import *
from reel_kit import _d

HERE = os.path.dirname(os.path.abspath(__file__))
CUES = [
    # id, escena, quién, subtítulo, voz, sfx
    ("c01", "hook", "marc", "*스페인 사람*이 서울 바스크 치즈케이크를 먹어 봤어요!", "스페인 사람이, 서울 바스크 치즈케이크를 먹어 봤어요!", [("whoosh", 0), ("riser", 0.3)]),
    ("c02", "hook", "cake", "결과는요?!", "결과는요?!", [("boing", 0.05)]),
    ("c03h", "intro", "marc", "*¡Hola!*", "¡Hola!", [("pop", 0.05)]),
    ("c03", "intro", "marc", "스페인에서 온 *마크*예요!", "스페인에서 온 마크예요!", [("stamp", 0.1), ("sparkle", 0.4)]),
    ("c04", "seoul", "marc", "서울 치즈케이크, *맛있어요!*", "서울 치즈케이크, 맛있어요!", [("pop", 0.3), ("sparkle", 1.2)]),
    ("c05", "seoul", "marc", "그런데… *조금* 달라요", "그런데... 조금 달라요.", [("scratch", 0)]),
    ("c06", "seoul", "cake", "뭐가 달라요?", "뭐가 달라요?", [("boing", 0)]),
    ("c07", "r1", "marc", "첫째는 *크기!*", "첫째는 크기!", [("whoosh-short", 0), ("pop", 0.3)]),
    ("c08", "r1", "marc", "서울은 *작고 예쁜 조각*이 많아요", "서울은, 작고, 예쁜 조각이 많아요.", [("whoosh-short", 0), ("pop", 0.4), ("pop", 0.6), ("pop", 0.8)]),
    ("c09", "r1", "marc", "스페인은 *큰 한 판*을 다 같이 나눠 먹어요", "스페인은 큰 한 판을, 다 같이 나눠 먹어요.", [("whoosh-short", 0), ("boing", 0.3), ("ding", 1.6)]),
    ("c10", "r2", "marc", "둘째는 *토핑!* 서울은 정말 다양해요", "둘째는 토핑! 서울은 정말 다양해요.", [("whoosh-short", 0), ("pop", 0.9), ("pop", 1.1), ("pop", 1.3)]),
    ("c11", "r2", "cake", "저는 토핑 *없어요!*", "저는 토핑 없어요!", [("boing", 0)]),
    ("c12", "r2", "marc", "원조는 아무것도 안 올려요. *오직 치즈 맛!*", "원조는 아무것도 안 올려요. 오직 치즈 맛!", [("whoosh-short", 0), ("stamp", 1.0), ("sparkle", 1.3)]),
    ("c13", "r3", "marc", "셋째는 *먹는 순간!*", "셋째는 먹는 순간!", [("whoosh-short", 0), ("pop", 0.3)]),
    ("c14", "r3", "marc", "서울은 예쁜 *카페*에서, 커피랑 같이", "서울은 예쁜 카페에서, 커피랑 같이.", [("whoosh-short", 0), ("pop", 0.5), ("pop", 1.2)]),
    ("c15", "r3", "marc", "스페인은 밥 먹고 나서, *디저트로 다 같이!*", "스페인은 밥 먹고 나서, 디저트로 다 같이!", [("whoosh-short", 0), ("pop", 0.4), ("ding", 1.4)]),
    ("c16", "ours", "cake", "그럼 *우리*는요?", "그럼 우리는요?", [("boing", 0)]),
    ("c17", "ours", "marc", "빠치즈케이크는 *스페인에서 먹던 그대로* 만들어요!", "빠치즈 케이크는, 스페인에서 먹던 그대로 만들어요!", [("whoosh", 0), ("sparkle", 1.2)]),
    ("c18", "cta", "cake", "*12월 16일* 판매 오픈!", "십이월 십육일, 판매 오픈!", [("stamp", 0), ("sparkle", 0.25)]),
    ("c19", "cta", "marc", "*팔로우*하고 *프로필 링크*에서 만나요!", "팔로우하고, 프로필 링크에서 만나요!", [("pop", 0.05), ("pop", 0.4)]),
]
WHO = {c[0]: c[2] for c in CUES}

cf = os.path.join(HERE, "voice/cues.json")
old = {c["id"]: c for c in json.load(open(cf))["cues"]} if os.path.exists(cf) else {}
old = {k: v for k, v in old.items() if v.get("say") == next((c[4] for c in CUES if c[0] == k), None)}
CUE_GAP = {"c03": 0.12}
json.dump({
    "_nota": "Reel 26 v2 · 서울 vs 원조, contado por Marc (de España) y la tartita. Diálogo con 'runs': las frases seguidas de un mismo personaje van en una sola toma para que la entonación enlace. Coreano pendiente de Hyunseo.",
    "speakers": {
        "marc": {"name": "마크 · Jinho (natural)", "voice_id": "nrHAD53jYEGsNyVoQiv6", "speed": 1.1, "stability": 0.4, "style": 0.55},
        "cake": {"name": "빠치 케이크 · Sena (mona)", "voice_id": "vJ170fCwESgE1tjW39So", "speed": 1.12, "stability": 0.35, "style": 0.6},
    },
    "runs": True, "gap": 0.14, "max_gap": 0.22, "atempo": 1.06, "tail": 0.7, "sfx_volume": SFX_VOL,
    "cues": [{**{k: v for k, v in old.get(i, {}).items() if k in ("start", "end")},
              "id": i, "scene": s, "who": w, "text": t, "say": y, "sfx": [list(x) for x in fx], **({"gap": CUE_GAP[i]} if i in CUE_GAP else {})} for i, s, w, t, y, fx in CUES],
}, open(cf, "w"), ensure_ascii=False, indent=2)

def M(n, h):  # Marc: idle (cuerpo entero), bust-talk, bust-shock
    return F("marc", n, h)

WASH = BG("x", 0.28).split("/>", 1)[1]
def SPLIT(left, right):
    """fondo partido: izquierda Seúl, derecha España, con una costura de rotulador en el centro."""
    return (f'<div class="vid" id="ID-bg">'
            f'<img class="vid" src="assets/bg/{left}.jpg" style="clip-path: inset(0 50% 0 0)" alt="" />'
            f'<img class="vid" src="assets/bg/{right}.jpg" style="clip-path: inset(0 0 0 50%)" alt="" /></div>{WASH}'
            '<svg viewBox="0 0 20 1920" style="position: absolute; left: 530px; top: 0; width: 20px; height: 1920px" data-layout-ignore>'
            '<path d="M10 0 Q 4 480 12 960 Q 18 1440 8 1920" fill="none" stroke="#3a2418" stroke-width="8" stroke-linecap="round"/></svg>')

# porción con toppings (versión «café de Seúl»): nata, fresas y hojita; arriba marroncita
fancy = _d("fancy", "0 0 300 260", f"""
  <path d="M20 120 L 280 120 L 260 240 L 40 240 Z" fill="#fbe6b0" {INK}/>
  <path d="M16 122 Q 150 92 284 122 L 284 138 Q 150 112 16 138 Z" fill="#b5732f" {INK}/>
  <path d="M40 120 Q 40 80 80 84 Q 90 54 120 70 Q 150 40 180 70 Q 210 54 222 84 Q 262 80 260 120 Z" fill="#ffffff" {INK}/>
  <path d="M110 64 Q 100 20 130 18 Q 160 20 150 64 Z" fill="#e8432c" {INK}/><circle cx="122" cy="40" r="3" fill="#ffe27a"/><circle cx="138" cy="50" r="3" fill="#ffe27a"/>
  <path d="M190 74 Q 186 40 210 40 Q 232 42 222 76 Z" fill="#e8432c" {INK}/>
  <path d="M150 20 Q 170 0 186 12 Q 170 26 150 20 Z" fill="#6cc48a" {INK}/>
  <path d="M60 104 Q 90 96 110 108 M180 104 Q 210 96 240 106" fill="none" stroke="#7a4a8a" stroke-width="7" stroke-linecap="round"/>""")

# migas del mordisco
def crumbs(pre, x, y):
    return "".join(svg(f"{pre}{i}", "0 0 40 40", x, y, 34, 34, f'<circle cx="20" cy="20" r="13" fill="{c}" {INK}/>')
                   for i, c in enumerate(["#fbe6b0", "#b5732f", "#fbe6b0", "#d9a35a", "#fbe6b0"]))
def crumbs_js(pre, t):
    dirs = [(-110, -90), (90, -120), (-60, 80), (130, 40), (10, -150)]
    return "".join(f'tl.set("#{pre}{i}", {{ opacity: 1 }}, {t}); tl.fromTo("#{pre}{i}", {{ x: 0, y: 0, scale: 0.6 }}, {{ x: {dx}, y: {dy}, scale: 1, rotation: 200, duration: 0.45, ease: "power2.out", immediateRender: false }}, {t}); tl.to("#{pre}{i}", {{ opacity: 0, duration: 0.2 }}, {t} + 0.45);'
                   for i, (dx, dy) in enumerate(dirs))

SWEAT = svg("s-sw", "0 0 60 80", 405, 1210, 50, 66, '<path d="M30 6 Q 54 44 50 58 Q 44 76 30 76 Q 16 76 10 58 Q 6 44 30 6 Z" fill="#bfe0f7" stroke="#3a2418" stroke-width="6"/>')

S = {}

S["hook"] = dict(css="", body=f"""
    {SPLIT("seoul-b", "donostia-b")}
    <div class="cam" id="ID-cam">
      {stk("h-se", "b", "서울", 140, 650, 84)}
      {big("h-vs", "vs", 420, 640, 240, 120, "#3a2418")}
      {stk("h-or", "o", "원조", 710, 650, 84)}
      {img("h-sl", "sprites/prop-slice.png", 330, 830, 420)}
      {ch("h-ma", 330, 1560, [M("bust-talk", 420), M("bust-shock", 420)], hidden=True)}
      {ch("h-ca", 820, 1560, [C("talk", 300), C("panic", 300)], hidden=True)}
    </div>
""", js="""
    tl.fromTo("#ID-cam", { scale: 1.35, x: 540 - 540 * 1.35, y: 960 - 1000 * 1.35 }, { scale: 1, x: 0, y: 0, duration: 0.5, ease: "power3.out" }, 0);
    pop("#h-se", 0.05, -6, 0.22); pop("#h-vs", 0.2, 0, 0.18); pop("#h-or", 0.32, 5, 0.22);
    tl.set("#h-sl", { opacity: 1 }, 0.1); tl.fromTo("#h-sl", { scale: 0.2, rotation: -25 }, { scale: 1, rotation: 0, duration: 0.32, ease: "back.out(1.8)", immediateRender: false }, 0.1);
    loop("#h-sl", 0.5, T.c02, { x: -18, rotation: -5 }, { x: 18, rotation: 5 }, 0.35);
    upIn("#h-ma", 0.05); talk("#h-ma", 0.3, E.c01); sway("#h-ma", 0.3, E.c01, 3, 0.4);
    upIn("#h-ca", T.c02 - 0.15); pose("h-ca", "panic", T.c02); hop("#h-ca", T.c02 + 0.05, 60);
    pose("h-ma", "bust-shock", T.c02 + 0.1);
    tl.to("#h-sl", { scale: 1.25, duration: 0.2, ease: "back.out(3)" }, T.c02);
    shake("#h-vs", T.c02, 10, 0.3);
""")

S["intro"] = dict(css="", body=f"""
    {BG("donostia-b", 0.22)}
    <div class="cam" id="ID-cam">
      {bub("i-hola", "¡Hola!", 420, 640, 96, col="#ffe27a")}
      {flag("i-es", "es", 640, 880, 260)}
      {img("i-pin", "sprites/prop-pin.png", 720, 790, 100)}
      {stk("i-name", "y", "마크 · MARC", 560, 1090, 62)}
      {ch("i-ma", 310, 1560, [M("idle", 760)], hidden=True)}
    </div>
""", js="""
    tl.set("#i-ma", { opacity: 1 }, 0);
    tl.fromTo("#i-ma", { x: -700, rotation: -12 }, { x: 0, rotation: 0, duration: 0.3, ease: "back.out(1.5)", immediateRender: false }, 0);
    hop("#i-ma", 0.32, 70);
    pop("#i-hola", 0.05, -5, 0.24); loop("#i-hola", 0.4, 1.2, { rotation: -8 }, { rotation: 6 }, 0.18);
    loop("#i-ma", 0.6, D, { rotation: -4 }, { rotation: 4 }, 0.22);
    pop("#i-es", 0.35, 4, 0.24);
    tl.set("#i-pin", { opacity: 1 }, 0.5); tl.fromTo("#i-pin", { y: -400 }, { y: 0, duration: 0.28, ease: "bounce.out", immediateRender: false }, 0.5);
    pop("#i-name", 0.6, -4, 0.24);
    cam(0.7, 1.06, 540, 1000, 0.8, "power2.inOut");
""")

S["seoul"] = dict(css="", body=f"""
    {BG("hook-seoul", 0.22)}
    <div class="cam" id="ID-cam">
      {img("s-sl", "sprites/prop-slice.png", 600, 760, 330)}
      {crumbs("s-cr", 520, 1100)}
      {stk("s-nyam", "y", "냠!", 560, 900, 90)}
      {heart("s-h1", 160, 900, 110)}{heart("s-h2", 470, 840, 90)}
      {stk("s-yum", "p", "맛있어요!", 580, 1120, 70)}
      {big("s-q", "?", 460, 700, 140, 180, "#3a7fd0")}
      {SWEAT}
      {ch("s-ma", 320, 1560, [M("bust-talk", 470), M("bust-shock", 470)], hidden=True)}
      {ch("s-ca", 840, 1560, [C("talk", 290), C("worried", 290)], hidden=True)}
    </div>
""", js="""
    punch(0);
    upIn("#s-ma", 0); talk("#s-ma", 0.2, E.c04);
    tl.set("#s-sl", { opacity: 1 }, 0.1); tl.fromTo("#s-sl", { x: 600, rotation: 20 }, { x: 0, rotation: 0, duration: 0.28, ease: "back.out(1.6)", immediateRender: false }, 0.1);
    // mordisco: la porción va a la boca de Marc, migas, «냠!», vuelve más pequeña
    tl.to("#s-sl", { x: -260, y: 380, scale: 0.55, rotation: -20, duration: 0.25, ease: "power2.in" }, 0.55);
    tl.fromTo("#s-ma", { scaleY: 1 }, { scaleY: 0.9, duration: 0.08, yoyo: true, repeat: 3, ease: "none", immediateRender: false }, 0.8);
    """ + crumbs_js("s-cr", 0.8) + """
    pop("#s-nyam", 0.8, -8, 0.2); out("#s-nyam", 1.4);
    tl.to("#s-sl", { x: 0, y: 0, scale: 0.85, rotation: 0, duration: 0.3, ease: "back.out(1.6)" }, 1.15);
    pop("#s-yum", 1.0, -5, 0.24);
    pop("#s-h1", 1.1, -12, 0.22); pop("#s-h2", 1.25, 10, 0.22);
    bob("#s-h1", 1.35, T.c05 + 0.3, 14, 0.35); bob("#s-h2", 1.5, T.c05 + 0.3, 14, 0.35);
    out("#s-yum", T.c05 + 0.3); out("#s-h1", T.c05 + 0.3); out("#s-h2", T.c05 + 0.3);
    pose("s-ma", "bust-shock", T.c05 + 0.25); shake("#s-ma", T.c05 + 0.25, 10, 0.3);
    tl.set("#s-sw", { opacity: 1 }, T.c05 + 0.4); tl.fromTo("#s-sw", { y: 0 }, { y: 40, duration: 0.8, ease: "power1.in", immediateRender: false }, T.c05 + 0.4);
    talk("#s-ma", T.c05, E.c05);
    pop("#s-q", T.c05 + 0.5, 8, 0.24); loop("#s-q", T.c05 + 0.8, D, { rotation: -10 }, { rotation: 10 }, 0.25);
    upIn("#s-ca", T.c06 - 0.15); pose("s-ca", "worried", T.c06 + 0.15); talk("#s-ca", T.c06, E.c06);
    tl.to("#s-ma", { rotation: 8, duration: 0.2 }, T.c06);
""")

def duel(pre, title, title_col, l_cue, r_cue, art, art_js, extra_ch="", extra_js="", bgl="seoul-b", bgr="donostia-b"):
    """Comparación con fondo partido. La cámara enfoca Seúl en l_cue y España en r_cue; Marc se inclina hacia cada lado."""
    return dict(css="", body=f"""
    {SPLIT(bgl, bgr)}
    <div class="cam" id="ID-cam">
      {stk(pre + "-t", title_col, title, 300, 620, 80)}
      {stk(pre + "-l", "b", "서울", 170, 770, 56)}
      {stk(pre + "-r", "o", "스페인", 700, 770, 56)}
      {art}
      {ch(pre + "-ma", 540, 1600, [M("bust-talk", 300), M("bust-shock", 300)], hidden=True)}
      {extra_ch}
    </div>
""", js=f"""
    punch(0);
    tl.fromTo("#{pre}-t", {{ scale: 2.2, opacity: 0, rotation: -10 }}, {{ scale: 1, opacity: 1, rotation: -3, duration: 0.22, ease: "power4.in" }}, 0.05);
    pop("#{pre}-l", 0.3, -4, 0.22); pop("#{pre}-r", 0.4, 4, 0.22);
    upIn("#{pre}-ma", 0.1); talk("#{pre}-ma", 0.3, E.{r_cue});
    // cámara: Seúl → España → plano general
    cam(T.{l_cue}, 1.04, 500, 980, 0.4, "power2.inOut");
    tl.to("#{pre}-ma", {{ rotation: -9, x: -40, duration: 0.25 }}, T.{l_cue});
    cam(T.{r_cue}, 1.04, 580, 980, 0.4, "power2.inOut");
    tl.to("#{pre}-ma", {{ rotation: 9, x: 40, duration: 0.25 }}, T.{r_cue});
    tl.to("#{pre}-t", {{ opacity: 0, duration: 0.15 }}, T.{l_cue} + 0.6);
    {art_js}
    {extra_js}
""")

S["r1"] = duel("a", "① 크기", "y", "c08", "c09",
    "".join(img(f"a-s{i}", "sprites/prop-slice.png", x, y, 150) for i, (x, y) in enumerate([(110, 900), (290, 920), (190, 1060)]))
    + stk("a-sl", "w", "작고 예쁘게", 120, 1170, 50)
    + whole_cake("a-w", 600, 880, 380) + stk("a-wl", "w", "큰 한 판!", 670, 1170, 50)
    + "".join(heart(f"a-h{i}", 640 + i * 110, 1250, 70) for i in range(3)),
    " ".join(f'pop("#a-s{i}", T.c08 + {0.4 + i * 0.2:.1f}, {(i - 1) * 8}, 0.24);' for i in range(3)) + """
    pop("#a-sl", T.c08 + 1.1, -3, 0.24);
    tl.set("#a-w", { opacity: 1 }, T.c09 + 0.3); tl.fromTo("#a-w", { scale: 0.2, y: -300 }, { scale: 1, y: 0, duration: 0.4, ease: "back.out(1.8)", immediateRender: false }, T.c09 + 0.3);
    pop("#a-wl", T.c09 + 0.9, 3, 0.24);
    """ + " ".join(f'pop("#a-h{i}", T.c09 + {1.5 + i * 0.12:.2f}, {(i - 1) * 10}, 0.22);' for i in range(3)) + """
    cam(E.c09 - 0.1, 1, 540, 960, 0.4, "power2.inOut");""")

S["r2"] = duel("b", "② 토핑", "p", "c10", "c12",
    fancy("b-f", 110, 900, 330) + "".join(stk(f"b-t{i}", c, t, x, 1160, 44) for i, (c, t, x) in enumerate([("p", "딸기", 80), ("m", "말차", 220), ("l", "크림", 360)]))
    + img("b-o", "sprites/prop-slice.png", 640, 920, 300) + stamp("b-st", "오직 치즈 맛!", 570, 1160, 52),
    """pop("#b-f", T.c10 + 0.8, -4, 0.3); bob("#b-f", T.c10 + 1.2, D, 8, 0.45);
    """ + " ".join(f'pop("#b-t{i}", T.c10 + {1.0 + i * 0.2:.1f}, {(i - 1) * 6}, 0.22);' for i in range(3)) + """
    tl.set("#b-o", { opacity: 1 }, T.c11 - 0.1); tl.fromTo("#b-o", { x: 500 }, { x: 0, duration: 0.3, ease: "back.out(1.6)", immediateRender: false }, T.c11 - 0.1);
    stampIn("#b-st", T.c12 + 1.0, -5); shake("#ID-cam", T.c12 + 1.1, 8, 0.3);
    cam(E.c12 + 0.1, 1, 540, 960, 0.4, "power2.inOut");""",
    ch("b-ca", 880, 1600, [C("talk", 280), C("scold", 280), C("cheer", 280)], hidden=True),
    """upIn("#b-ca", T.c11 - 0.2); pose("b-ca", "scold", T.c11); talk("#b-ca", T.c11, E.c11); hop("#b-ca", T.c11 + 0.05, 45);
    pose("b-ma", "bust-shock", T.c11 + 0.1); pose("b-ma", "bust-talk", T.c12);
    pose("b-ca", "cheer", T.c12 + 1.0); hop("#b-ca", T.c12 + 1.05, 55);""",
    bgl="hook-seoul")

S["r3"] = duel("c", "③ 먹는 순간", "m", "c14", "c15",
    cup("c-cup", 120, 900, 190) + img("c-sl", "sprites/prop-slice.png", 290, 960, 170) + stk("c-cafe", "b", "카페 · 커피", 130, 1150, 52)
    + pintxo("c-px", 600, 880, 180) + img("c-sl2", "sprites/prop-slice.png", 790, 960, 170) + stk("c-bar", "o", "식사 후 · 다 같이", 600, 1150, 52),
    """pop("#c-cup", T.c14 + 0.5, -5, 0.26); pop("#c-sl", T.c14 + 0.7, 6, 0.24); pop("#c-cafe", T.c14 + 1.2, -3, 0.24);
    bob("#c-cup", T.c14 + 0.9, D, 8, 0.4);
    pop("#c-px", T.c15 + 0.4, 5, 0.26); pop("#c-sl2", T.c15 + 0.7, -6, 0.24); pop("#c-bar", T.c15 + 0.9, 3, 0.24);
    sway("#c-px", T.c15 + 0.8, D, 5, 0.3);
    cam(E.c15 - 0.1, 1, 540, 960, 0.4, "power2.inOut");""")

S["ours"] = dict(css="", body=f"""
    {BG("cafe-a", 0.25)}
    <div class="cam" id="ID-cam">
      {rays("o-rays", 140, 520, 800)}
      {whole_cake("o-w", 330, 760, 420)}
      {box("o-bx", 90, 1000, 260)}
      {flag("o-es", "es", 790, 1010, 170)}
      {stk("o-l", "m", "스페인에서 먹던 그대로", 210, 1150, 62)}
      {ch("o-ca", 830, 1600, [C("worried", 300), C("cheer", 300)], hidden=True)}
      {ch("o-ma", 300, 1600, [M("bust-talk", 360)], hidden=True)}
    </div>
""", js="""
    punch(0);
    upIn("#o-ca", 0); talk("#o-ca", 0.1, E.c16); hop("#o-ca", 0.2, 40);
    upIn("#o-ma", T.c17 - 0.1); talk("#o-ma", T.c17 + 0.1, E.c17); sway("#o-ma", T.c17, D, 4, 0.35);
    """ + rays_js("o-rays", "T.c17") + """
    tl.set("#o-w", { opacity: 1 }, T.c17); tl.fromTo("#o-w", { scale: 0.2, rotation: -15 }, { scale: 1, rotation: 0, duration: 0.4, ease: "back.out(1.8)", immediateRender: false }, T.c17);
    pop("#o-bx", T.c17 + 0.5, -6, 0.26); pop("#o-es", T.c17 + 0.7, 6, 0.24);
    pop("#o-l", T.c17 + 0.9, -2, 0.26);
    pose("o-ca", "cheer", T.c17 + 1.0); hop("#o-ca", T.c17 + 1.05, 60);
    cam(T.c17 + 0.2, 1.06, 540, 1000, 1.2, "power1.inOut");
""")

# CTA: como el común, con Marc en lugar de Patxi (y Marc salta)
S["cta"] = cta_scene("c18", "c19")
S["cta"]["body"] = S["cta"]["body"].replace(ch("ct-pa", 290, 1570, [P("forced", 410), P("idle", 410)]), ch("ct-pa", 290, 1570, [M("idle", 470)]))
S["cta"]["js"] += "\n    hop(\"#ct-pa\", T.c19 + 0.2, 60);"

write_reel(__file__, S, "Reel 26 · 서울 vs 원조 (Marc + 빠치 케이크)")

# subtítulos: etiqueta de quién habla (마크 azul / 빠치 rosa) encima del texto
capf = os.path.join(HERE, "compositions/captions.html")
cap = open(capf).read()
cap = cap.replace("    .cap-in em {", """    .who { display: inline-block; font-family: "Gaegu", sans-serif; font-weight: 700; font-size: 60px; line-height: 1; padding: 6px 30px 12px; border: 5px solid #241a14; border-radius: 30px; color: #241a14; box-shadow: 4px 5px 0 rgba(36,26,20,0.25); }
    .who-marc { background: #bfe0f7; } .who-cake { background: #ffc4cf; }
    .cap-in.cake { color: #fff0f3; }
    .cap-in em {""", 1)
for cid, who in WHO.items():
    tag = "마크" if who == "marc" else "빠치"
    cap = re.sub(rf'(<div id="{cid}" class="cap clip"[^>]*>\s*)<span id="{cid}-in" class="cap-in">',
                 rf'\1<span class="who who-{who}">{tag}</span><span id="{cid}-in" class="cap-in {who}">', cap)
open(capf, "w").write(cap)
print("captions: etiquetas", len(WHO))
