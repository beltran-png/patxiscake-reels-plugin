# Reel 24 · «빌바오 사람처럼 인사하고 싶다면?» — 5 palabras: aupa, Botxo (apodo de Bilbao), pintxo, txapela, agur.
# No repite las del reel 10 (kaixo, eskerrik asko, on egin).
# Uso (desde esta carpeta): python3 build-scenes.py && node ../../tools/make-dialogue.mjs .
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools"))
from reel_kit import *

make_cues(__file__, "Reel 24 · 빌바오 단어 5개. Botxo/Bocho = apodo de Bilbao (la ciudad está en un valle rodeado de montes). Pronunciación en hangul pendiente de Hyunseo.", [
    ("c01", "hook", "빌바오 사람처럼 *인사*하고 싶다면?", "빌바오 사람처럼, 인사하고 싶다면?", [("pop", 0), ("riser", 0.3)]),
    ("c02", "hook", "딱 *다섯 단어*만 외워요!", "딱 다섯 단어만, 외워요!", [("pop", 0.3), ("pop", 0.5), ("pop", 0.7), ("pop", 0.9), ("pop", 1.1)]),
    ("c03", "w1", "*아우파!* 안녕! 그리고 *파이팅!*", "아우파! 안녕! 그리고 파이팅!", [("ding", 0), ("stamp", 1.4)]),
    ("c04", "w1", "만날 때도, 응원할 때도 *아우파*!", "만날 때도, 응원할 때도, 아우파!", [("pop", 0.3), ("sparkle", 1.6)]),
    ("c05", "w2", "*보초*, 빌바오의 *별명*이에요", "보초! 빌바오의 별명이에요.", [("ding", 0), ("pop", 0.8)]),
    ("c06", "w2", "산에 둘러싸인 *움푹한 곳*이라서요", "산에 둘러싸인, 움푹한 곳이라서요.", [("whoosh", 0.3), ("pop", 1.4)]),
    ("c07", "w3", "*핀초*, 빵 위에 올린 *한입 요리*", "핀초! 빵 위에 올린, 한입 요리.", [("ding", 0), ("pop", 0.9), ("pop", 1.1)]),
    ("c08", "w3", "바에서 *하나씩* 골라 먹어요", "바에서, 하나씩 골라 먹어요.", [("pop", 0.3), ("pop", 0.6), ("pop", 0.9)]),
    ("c09", "w4", "*차펠라*, 바스크 *베레모*예요", "차펠라! 바스크 베레모예요.", [("ding", 0), ("whoosh-short", 0.7)]),
    ("c10", "w4", "우리 마스코트도 *쓰고 있죠*?", "우리 마스코트도, 쓰고 있죠?", [("boing", 0.6), ("sparkle", 0.9)]),
    ("c11", "w5", "헤어질 땐, *아구르!*", "헤어질 땐, 아구르!", [("ding", 0.6), ("pop", 0.8)]),
    ("c12", "ask", "댓글에 *아우파!* 남겨 주세요", "댓글에, 아우파! 남겨 주세요!", [("pop", 0.3), ("ding", 1.2)]),
    ("c13", "end", "바스크에서 온 맛, *빠치즈케이크*!", "바스크에서 온 맛, 빠치즈케이크!", [("sparkle", 0.3)]),
    ("c14", "cta", "*12월 16일* 판매 오픈!", "십이월 십육일, 판매 오픈!", [("stamp", 0), ("sparkle", 0.25)]),
    ("c15", "cta", "*팔로우*하고 *프로필 링크*에서 만나요!", "팔로우하고, 프로필 링크에서 만나요!", [("pop", 0.05), ("pop", 0.4)]),
], stability=0.38, style=0.6)

def word(id_, ko, lat, mean, col, y=650):
    return (stk(id_, col, f'{ko} <span style="font-size: 0.55em; color: #8a5428">{lat}</span>', 120, y, 110)
            + stk(id_ + "m", "w", mean, 160, y + 170, 56))

def word_js(id_, t):
    return f'tl.fromTo("#{id_}", {{ scale: 2.2, opacity: 0, rotation: -12 }}, {{ scale: 1, opacity: 1, rotation: -3, duration: 0.2, ease: "power4.in" }}, {t}); pop("#{id_}m", {t} + 0.5, 2, 0.24);'

S = {}

S["hook"] = dict(css="", body=f"""
    {BG("donostia-b", 0.2)}
    <div class="cam" id="ID-cam">
      {bub("h-b", "Aupa!", 330, 700, 120)}
      {"".join(stk(f"h-w{i}", c, w, 90 + (i % 3) * 300, 960 + (i // 3) * 130, 52) for i, (c, w) in enumerate([("y", "Aupa"), ("p", "Botxo"), ("m", "Pintxo"), ("l", "Txapela"), ("o", "Agur")]))}
      {ch("h-pa", 240, 1610, [P("idle", 360), P("forced", 360)], hidden=True)}
      {ch("h-ca", 840, 1610, [C("talk", 300), C("cheer", 300)], hidden=True)}
    </div>
""", js="""
    tl.fromTo("#ID-cam", { scale: 1.25, x: 540 - 540 * 1.25, y: 960 - 900 * 1.25 }, { scale: 1, x: 0, y: 0, duration: 0.7, ease: "power3.out" }, 0);
    pop("#h-b", 0.2, -4, 0.3); sway("#h-b", 0.6, D, 3, 0.4);
    upIn("#h-pa", 0.1); upIn("#h-ca", 0.2); talk("#h-ca", 0.4, T.c02);
    """ + " ".join(f'pop("#h-w{i}", T.c02 + {0.3 + i * 0.2:.1f}, {(i % 2) * 8 - 4}, 0.24);' for i in range(5)) + """
    pose("h-pa", "forced", T.c02 + 1.2); pose("h-ca", "cheer", T.c02 + 1.2); hop("#h-ca", T.c02 + 1.25, 50);
""")

S["w1"] = dict(css="", body=f"""
    {BG("donostia-b", 0.3)}
    <div class="cam" id="ID-cam">
      {word("a-w", "아우파!", "Aupa", "= 안녕! / 파이팅!", "y")}
      {bub("a-b1", "안녕!", 140, 1060, 80)}
      {bub("a-b2", "파이팅!", 560, 1060, 80, right=True)}
      {ch("a-pa", 230, 1610, [P("idle", 360), P("forced", 360)], hidden=True)}
      {ch("a-ma", 840, 1610, [F("marc", "idle", 360)], hidden=True)}
    </div>
""", js="""
    punch(0);
    """ + word_js("a-w", 0.05) + """
    upIn("#a-pa", 0.2); upIn("#a-ma", 0.3);
    pop("#a-b1", T.c04 + 0.3, -3, 0.26); pose("a-pa", "forced", T.c04 + 0.3); hop("#a-pa", T.c04 + 0.35, 30);
    pop("#a-b2", T.c04 + 1.4, 3, 0.26); hop("#a-ma", T.c04 + 1.45, 50); hop("#a-ma", T.c04 + 1.8, 40);
""")

S["w2"] = dict(css="", body=f"""
    <div class="vid" style="background: #cdeefa"></div>
    <div class="cam" id="ID-cam">
      {word("b-w", "보초", "Botxo", "= 빌바오의 별명", "p")}
      {hills("b-hl", 90, 1000, 900)}
      {img("b-pin", "sprites/prop-pin.png", 470, 960, 120)}
      {stk("b-l", "m", "움푹한 곳 = 보초", 130, 1400, 52)}
      {ch("b-ca", 870, 1640, [C("talk", 260), C("point", 260)], hidden=True)}
      <svg viewBox="0 0 900 200" style="position: absolute; left: 90px; top: 1140px; width: 900px; height: 200px" data-layout-ignore><path id="b-arc" class="red" d="M120 20 Q 450 260 780 20" style="opacity: 0"/></svg>
    </div>
""", js="""
    punch(0);
    """ + word_js("b-w", 0.05) + """
    tl.set("#b-hl", { opacity: 1 }, 0.3); tl.fromTo("#b-hl", { y: 500 }, { y: 0, duration: 0.35, ease: "back.out(1.4)", immediateRender: false }, 0.3);
    tl.set("#b-pin", { opacity: 1 }, 0.9); tl.fromTo("#b-pin", { y: -400 }, { y: 0, duration: 0.3, ease: "bounce.out", immediateRender: false }, 0.9);
    draw("#b-arc", T.c06 + 0.3, 0.6);
    pop("#b-l", T.c06 + 1.4, -3, 0.24);
    upIn("#b-ca", 0.3); pose("b-ca", "point", T.c06 + 1.4); hop("#b-ca", T.c06 + 1.45, 40);
""")

S["w3"] = dict(css="", body=f"""
    {BG("cafe-c", 0.3)}
    <div class="cam" id="ID-cam">
      {word("c-w", "핀초", "Pintxo", "= 한입 요리", "m")}
      {"".join(pintxo(f"c-p{i}", 110 + i * 300, 1030 + (i % 2) * 30, 240) for i in range(3))}
      <div id="c-bar" style="position: absolute; left: 70px; top: 1260px; width: 940px; height: 34px; background: #a8743e; border: 6px solid #3a2418; border-radius: 12px; opacity: 0"></div>
      {ch("c-pa", 880, 1640, [P("idle", 1)], hidden=True)}
    </div>
""", js="""
    punch(0);
    """ + word_js("c-w", 0.05) + """
    tl.set("#c-bar", { opacity: 1 }, 0.3); tl.fromTo("#c-bar", { scaleX: 0 }, { scaleX: 1, duration: 0.3, ease: "power3.out", immediateRender: false }, 0.3);
    pop("#c-p0", T.c07 + 0.9, -4, 0.26); pop("#c-p1", T.c07 + 1.1, 4, 0.26); pop("#c-p2", T.c07 + 1.3, -2, 0.26);
    """ + " ".join(f'hop("#c-p{i}", T.c08 + {0.3 + i * 0.3:.1f}, 60);' for i in range(3)) + """
""")
S["w3"]["body"] = S["w3"]["body"].replace(ch("c-pa", 880, 1640, [P("idle", 1)], hidden=True), ch("c-pa", 860, 1640, [P("idle", 330), P("eat", 330)], hidden=True))
S["w3"]["js"] += '\n    upIn("#c-pa", 0.2); pose("c-pa", "eat", T.c08 + 0.6);'

S["w4"] = dict(css="", body=f"""
    {BG("donostia-b", 0.3)}
    <div class="cam" id="ID-cam">
      {word("d-w", "차펠라", "Txapela", "= 바스크 베레모", "l")}
      {txapela("d-tx", 320, 1000, 440)}
      <svg viewBox="0 0 300 200" style="position: absolute; left: 640px; top: 1080px; width: 300px; height: 200px" data-layout-ignore><path id="d-ar" class="red" d="M20 20 Q 200 20 250 170 M215 150 L 252 178 L 270 135" style="opacity: 0"/></svg>
      {ch("d-ca", 850, 1640, [C("talk", 340), C("point", 340), C("cheer", 340)], hidden=True)}
    </div>
""", js="""
    punch(0);
    """ + word_js("d-w", 0.05) + """
    tl.set("#d-tx", { opacity: 1 }, T.c09 + 0.7); tl.fromTo("#d-tx", { y: -800, rotation: -40 }, { y: 0, rotation: -4, duration: 0.4, ease: "bounce.out", immediateRender: false }, T.c09 + 0.7);
    sway("#d-tx", T.c09 + 1.2, D, 4, 0.5);
    upIn("#d-ca", T.c10 + 0.2); pose("d-ca", "point", T.c10 + 0.6);
    draw("#d-ar", T.c10 + 0.6, 0.35);
    pose("d-ca", "cheer", T.c10 + 1.2); hop("#d-ca", T.c10 + 1.25, 50);
""")

S["w5"] = dict(css="", body=f"""
    {BG("donostia-b", 0.25)}
    <div class="cam" id="ID-cam">
      {word("e-w", "아구르!", "Agur", "= 안녕히! (헤어질 때)", "o")}
      <svg viewBox="0 0 200 200" style="position: absolute; left: 70px; top: 1050px; width: 200px; height: 200px" data-layout-ignore><path id="e-wv1" class="ink" d="M40 120 Q 20 80 50 40 M70 140 Q 40 90 80 30" style="opacity: 0"/></svg>
      {ch("e-pa", 260, 1610, [P("forced", 380)], hidden=True)}
      {ch("e-yu", 820, 1610, [F("yuki", "idle", 420)], hidden=True)}
      {bub("e-b", "Agur!", 520, 1060, 90, right=True)}
    </div>
""", js="""
    punch(0);
    upIn("#e-pa", 0.1); upIn("#e-yu", 0.2);
    """ + word_js("e-w", "T.c11 + 0.6") + """
    pop("#e-b", T.c11 + 0.9, 3, 0.26);
    draw("#e-wv1", T.c11 + 0.8, 0.3);
    loop("#e-pa", T.c11 + 0.8, D, { rotation: -4 }, { rotation: 4 }, 0.25);
    tl.to(["#e-pa", "#e-yu"], { x: (i) => (i ? 300 : -300), opacity: 0, duration: 0.4, ease: "power2.in" }, D - 0.45);
""")

S["ask"] = dict(css="", body=f"""
    {BG("cafe-a", 0.25)}
    <div class="cam" id="ID-cam">
      {img("k-cm", "sprites/prop-comment.png", 330, 660, 420)}
      {bub("k-b", "Aupa!", 200, 1060, 120)}
      {ch("k-ca", 820, 1610, [C("talk", 320), C("cheer", 320)], hidden=True)}
    </div>
""", js="""
    punch(0);
    upIn("#k-ca", 0);
    pop("#k-cm", T.c12 + 0.3, -4, 0.3); bob("#k-cm", T.c12 + 0.7, D, 10, 0.45);
    pop("#k-b", T.c12 + 1.2, -3, 0.3);
    pose("k-ca", "cheer", T.c12 + 1.2); hop("#k-ca", T.c12 + 1.25, 50);
""")

S["end"] = dict(css="", body=f"""
    {BG("donostia-b", 0.3)}
    <div class="cam" id="ID-cam">
      {rays("e2-rays", 140, 560, 800)}
      {img("e2-sl", "sprites/prop-slice.png", 290, 760, 500)}
      {img("e2-pl", "sprites/prop-plane.png", 650, 640, 260)}
      {ch("e2-ca", 220, 1610, [C("cheer", 320)], hidden=True)}
    </div>
""", js="""
    punch(0);
    """ + rays_js("e2-rays", 0.05) + """
    tl.set("#e2-sl", { opacity: 1 }, 0.05); tl.fromTo("#e2-sl", { scale: 0.2, rotation: -20 }, { scale: 1, rotation: 0, duration: 0.35, ease: "back.out(1.8)", immediateRender: false }, 0.05);
    tl.set("#e2-pl", { opacity: 1 }, 0.3); tl.fromTo("#e2-pl", { x: -900, y: 100 }, { x: 0, y: 0, duration: 0.6, ease: "power2.out", immediateRender: false }, 0.3);
    upIn("#e2-ca", 0.2); hop("#e2-ca", 0.9, 50);
""")

S["cta"] = cta_scene("c14", "c15")

write_reel(__file__, S, "Reel 24 · 빌바오 단어 5개")
