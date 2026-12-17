# Reel 25 · «오해, 풀어 드릴게요!» — 4 mitos: ¿cruda por dentro?, ¿el color es un error?, ¿es japonesa?, ¿es muy difícil?
# No repite las preguntas del reel 09 (base de galleta, papel, Francia). Sin «탄»/«까맣게».
# Uso (desde esta carpeta): python3 build-scenes.py && node ../../tools/make-dialogue.mjs .
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools"))
from reel_kit import *

make_cues(__file__, "Reel 25 · 오해 4가지. Origen: La Viña, San Sebastián, 1990 (reel 05). Coreano pendiente de Hyunseo.", [
    ("c01", "hook", "바스크 치즈케이크에 대한 *오해*, 풀어 드릴게요!", "바스크 치즈케이크에 대한 오해, 풀어 드릴게요!", [("pop", 0), ("riser", 0.3)]),
    ("c02", "hook", "*진실*일까요, *오해*일까요?", "진실일까요? 오해일까요?", [("ding", 0.1), ("buzz", 0.9)]),
    ("c03", "q1", "하나, 속이 *덜 익었다*?", "하나! 속이 덜 익었다?", [("pop", 0), ("tick", 0.8), ("tick", 1.1)]),
    ("c04", "q1", "*오해*! 일부러 *크리미하게* 굽는 거예요", "오해예요! 일부러, 크리미하게 굽는 거예요.", [("stamp", 0), ("sparkle", 1.4)]),
    ("c05", "q2", "둘, 윗면 색은 *실수*다?", "둘! 윗면 색은, 실수다?", [("pop", 0), ("tick", 0.8), ("tick", 1.1)]),
    ("c06", "q2", "*오해*! 센 불에서 생긴 *캐러멜 색*이에요", "오해! 센 불에서 생긴, 캐러멜 색이에요.", [("stamp", 0), ("sparkle", 1.6)]),
    ("c07", "q3", "셋, *일본*에서 온 디저트다?", "셋! 일본에서 온 디저트다?", [("pop", 0), ("tick", 0.8), ("tick", 1.1)]),
    ("c08", "q3", "*오해*! 고향은 스페인 *산세바스티안*이에요", "오해! 고향은 스페인, 산세바스티안이에요.", [("stamp", 0), ("whoosh", 0.8), ("pop", 1.4)]),
    ("c09", "q4", "넷, 만들기 *엄청 어렵다*?", "넷! 만들기, 엄청 어렵다?", [("pop", 0), ("tick", 0.8), ("tick", 1.1)]),
    ("c10", "q4", "*반은 진실*! 재료는 단순, *불 조절*이 핵심", "반은 진실! 재료는 단순한데, 불 조절이 핵심이에요.", [("stamp", 0), ("pop", 1.4), ("ding", 2.4)]),
    ("c11", "ask", "몇 개나 *알고* 있었어요?", "몇 개나, 알고 있었어요?", [("pop", 0.3)]),
    ("c12", "ask", "*댓글*로 알려주세요!", "댓글로 알려주세요!", [("ding", 0.3)]),
    ("c13", "end", "오해 없이 *진짜 그대로*, 빠치즈케이크!", "오해 없이, 진짜 그대로! 빠치즈케이크!", [("sparkle", 0.3)]),
    ("c14", "cta", "*12월 16일* 판매 오픈!", "십이월 십육일, 판매 오픈!", [("stamp", 0), ("sparkle", 0.25)]),
    ("c15", "cta", "*팔로우*하고 *프로필 링크*에서 만나요!", "팔로우하고, 프로필 링크에서 만나요!", [("pop", 0.05), ("pop", 0.4)]),
], stability=0.38, style=0.6)

def myth(pre, bg, n, q, qa, ans, ans_col, art, art_js, ch_html, ch_js):
    """qa = frase de la pregunta, ans = frase de la respuesta (ids de cue)."""
    return dict(css="", body=f"""
    {BG(bg, 0.3)}
    <div class="cam" id="ID-cam">
      {stk(pre + "-q", "w", f"{n} {q}", 110, 640, 66)}
      {big(pre + "-qm", "?", 860, 610, 140, 170, "#3a7fd0")}
      {art}
      {stamp(pre + "-st", "오해!" if ans_col == "#e8432c" else "반은 진실!", 380 if ans_col == "#e8432c" else 340, 1230, 110, ans_col)}
      {ch_html}
    </div>
""", js=f"""
    punch(0);
    tl.fromTo("#{pre}-q", {{ scale: 2, opacity: 0, rotation: -10 }}, {{ scale: 1, opacity: 1, rotation: -2, duration: 0.22, ease: "power4.in" }}, 0.05);
    pop("#{pre}-qm", 0.5, 10, 0.24); loop("#{pre}-qm", 0.8, T.{ans}, {{ rotation: -12 }}, {{ rotation: 12 }}, 0.25);
    out("#{pre}-qm", T.{ans});
    stampIn("#{pre}-st", T.{ans}, -6); shake("#ID-cam", T.{ans} + 0.1, 8, 0.3);
    {art_js}
    {ch_js}
""")

S = {}

S["hook"] = dict(css="", body=f"""
    {BG("cafe-a", 0.2)}
    <div class="cam" id="ID-cam">
      {img("h-sl", "sprites/prop-slice.png", 300, 700, 480)}
      {stk("h-t", "m", "진실", 120, 1130, 100)}
      {big("h-vs", "vs", 450, 1140, 180, 120, "#3a2418")}
      {stk("h-f", "p", "오해", 680, 1130, 100)}
      {ch("h-pa", 200, 1610, [P("idle", 340), P("nervous-l", 340), P("nervous-r", 340)], hidden=True)}
      {ch("h-ca", 880, 1610, [C("talk", 280), C("shrug", 280)], hidden=True)}
    </div>
""", js="""
    tl.fromTo("#ID-cam", { scale: 1.3, x: 540 - 540 * 1.3, y: 960 - 900 * 1.3 }, { scale: 1, x: 0, y: 0, duration: 0.7, ease: "power3.out" }, 0);
    tl.set("#h-sl", { opacity: 1 }, 0); sway("#h-sl", 0.4, D, 3, 0.45);
    upIn("#h-pa", 0.1); upIn("#h-ca", 0.2); talk("#h-ca", 0.4, T.c02);
    pop("#h-t", T.c02 + 0.1, -6, 0.26); pop("#h-vs", T.c02 + 0.5, 0, 0.2); pop("#h-f", T.c02 + 0.9, 5, 0.26);
    pose("h-pa", "nervous-l", T.c02 + 0.4); pose("h-pa", "nervous-r", T.c02 + 0.8); pose("h-pa", "nervous-l", T.c02 + 1.2);
    pose("h-ca", "shrug", T.c02 + 0.9);
""")

S["q1"] = myth("a", "cafe-b", "①", "속이 덜 익었다?", "c03", "c04", "#e8432c",
    section("a-sec", 230, 800, 620) + stk("a-l", "y", "일부러 크리미!", 560, 1080, 56),
    """tl.set("#a-sec", { opacity: 1 }, 0.2); tl.fromTo("#a-sec", { y: 600 }, { y: 0, duration: 0.3, ease: "back.out(1.6)", immediateRender: false }, 0.2);
    tl.fromTo("#a-sec-flow", { scaleY: 0, transformOrigin: "50% 100%" }, { scaleY: 1.5, duration: 0.6, ease: "back.out(2)", immediateRender: false }, T.c04 + 1.2);
    pop("#a-l", T.c04 + 1.4, 4, 0.24);""",
    ch("a-pa", 180, 1610, [P("shock", 320), P("forced", 320)], hidden=True),
    """upIn("#a-pa", 0.3); pose("a-pa", "forced", T.c04 + 1.4); hop("#a-pa", T.c04 + 1.45, 30);""")

S["q2"] = myth("b", "cafe-c", "②", "윗면 색은 실수?", "c05", "c06", "#e8432c",
    img("b-sl", "sprites/prop-slice.png", 280, 780, 520) + sugar("b-su", 110, 1000, 130) + stk("b-l", "o", "= 캐러멜 색", 600, 1080, 56),
    """tl.set("#b-sl", { opacity: 1 }, 0.2); tl.fromTo("#b-sl", { scale: 0.3, rotation: -20 }, { scale: 1, rotation: 0, duration: 0.35, ease: "back.out(1.8)", immediateRender: false }, 0.2);
    pop("#b-su", T.c06 + 1.0, -8, 0.24); pop("#b-l", T.c06 + 1.6, 4, 0.24);""",
    ch("b-ca", 910, 1610, [C("worried", 300), C("cheer", 300)], hidden=True),
    """upIn("#b-ca", 0.3); pose("b-ca", "cheer", T.c06 + 0.2); hop("#b-ca", T.c06 + 0.25, 50);""")

S["q3"] = myth("c", "donostia-b", "③", "일본 디저트?", "c07", "c08", "#e8432c",
    flag("c-jp", "jp", 180, 820, 300) + X("c-x", 220, 790, 220) + flag("c-es", "es", 600, 820, 300) + img("c-pin", "sprites/prop-pin.png", 690, 700, 110)
    + stk("c-l", "m", "산세바스티안 · 1990", 470, 1060, 54),
    """pop("#c-jp", 0.3, -4, 0.26);
    stampIn("#c-x", T.c08 + 0.2, 0);
    pop("#c-es", T.c08 + 0.8, 4, 0.26);
    tl.set("#c-pin", { opacity: 1 }, T.c08 + 1.1); tl.fromTo("#c-pin", { y: -400 }, { y: 0, duration: 0.3, ease: "bounce.out", immediateRender: false }, T.c08 + 1.1);
    pop("#c-l", T.c08 + 1.4, -3, 0.24);""",
    ch("c-ma", 910, 1610, [F("marc", "idle", 380)], hidden=True),
    """upIn("#c-ma", T.c08 + 1.0); hop("#c-ma", T.c08 + 1.5, 40);""")

S["q4"] = myth("d", "cafe-c", "④", "만들기 엄청 어렵다?", "c09", "c10", "#f08a24",
    oven("d-ov", 560, 780, 360) + thermo("d-th", 940, 790, 80)
    + cheese_block("d-i1", 100, 820, 150) + egg("d-i2", 280, 800, 90) + sugar("d-i3", 120, 960, 110) + cream("d-i4", 280, 930, 90) + flour("d-i5", 390, 960, 110)
    + stk("d-a", "m", "재료 = 단순", 110, 1110, 52) + stk("d-b", "o", "불 조절 = 핵심!", 560, 1110, 52),
    """pop("#d-ov", 0.3, 0, 0.26); pop("#d-th", 0.5, 0, 0.24);
    """ + " ".join(f'pop("#d-i{i}", T.c10 + {1.0 + i * 0.1:.1f}, 0, 0.22);' for i in range(1, 6)) + """
    pop("#d-a", T.c10 + 1.5, -3, 0.24);
    tl.fromTo("#d-th-hg", { scaleY: 0.2, transformOrigin: "50% 100%" }, { scaleY: 1, duration: 0.8, ease: "power2.in", immediateRender: false }, T.c10 + 1.9);
    tl.fromTo("#d-ov-glow", { opacity: 0.15 }, { opacity: 0.9, duration: 0.8, immediateRender: false }, T.c10 + 1.9);
    pop("#d-b", T.c10 + 2.4, 3, 0.24);""",
    ch("d-pa", 180, 1640, [P("nervous-l", 300), P("forced", 300)], hidden=True),
    """upIn("#d-pa", 0.2); pose("d-pa", "forced", T.c10 + 2.4); hop("#d-pa", T.c10 + 2.45, 30);""")

S["ask"] = dict(css="", body=f"""
    {BG("cafe-a", 0.25)}
    <div class="cam" id="ID-cam">
      {img("k-cm", "sprites/prop-comment.png", 330, 660, 420)}
      {"".join(stk(f"k-n{i}", c, str(i + 1), 150 + i * 210, 1090, 100) for i, c in enumerate(["y", "p", "m", "l"]))}
      {ch("k-ca", 820, 1640, [C("talk", 280), C("cheer", 280)], hidden=True)}
    </div>
""", js="""
    punch(0);
    upIn("#k-ca", 0); talk("#k-ca", 0.2, T.c12);
    pop("#k-cm", T.c11 + 0.3, -4, 0.3); bob("#k-cm", T.c11 + 0.7, D, 10, 0.45);
    """ + " ".join(f'pop("#k-n{i}", T.c11 + {0.6 + i * 0.15:.2f}, {(i % 2) * 10 - 5}, 0.24);' for i in range(4)) + """
    pose("k-ca", "cheer", T.c12 + 0.3); hop("#k-ca", T.c12 + 0.35, 50);
""")

S["end"] = dict(css="", body=f"""
    {BG("donostia-b", 0.3)}
    <div class="cam" id="ID-cam">
      {rays("e-rays", 140, 560, 800)}
      {img("e-sl", "sprites/prop-slice.png", 290, 760, 500)}
      {check("e-ok", 760, 680, 180)}
      {ch("e-pa", 220, 1610, [P("eat", 380)], hidden=True)}
      {ch("e-ca", 870, 1610, [C("cheer", 300)], hidden=True)}
    </div>
""", js="""
    punch(0);
    """ + rays_js("e-rays", 0.05) + """
    tl.set("#e-sl", { opacity: 1 }, 0.05); tl.fromTo("#e-sl", { scale: 0.2, rotation: -20 }, { scale: 1, rotation: 0, duration: 0.35, ease: "back.out(1.8)", immediateRender: false }, 0.05);
    stampIn("#e-ok", 0.6, 0);
    upIn("#e-pa", 0.15); upIn("#e-ca", 0.25); hop("#e-ca", 0.9, 50);
""")

S["cta"] = cta_scene("c14", "c15")

write_reel(__file__, S, "Reel 25 · 오해 4가지")
