# Riser "de verdad" sin tonos: barrido de ruido rosa + platillo invertido + retumbe grave con pulso que acelera.
import math, random, struct, wave, sys
SR, T = 44100, float(sys.argv[2]) if len(sys.argv) > 2 else 2.3
N = int(SR * T)
def svf(x, fc_fn, q, mode):
    lp = bp = 0.0; out = []
    for i, s in enumerate(x):
        f = 2 * math.sin(math.pi * min(fc_fn(i), SR / 6) / SR)
        hp = s - lp - q * bp; bp += f * hp; lp += f * bp
        out.append(lp if mode == "lp" else bp if mode == "bp" else hp)
    return out
def norm(x):
    r = math.sqrt(sum(v * v for v in x) / len(x)) or 1; return [v / r for v in x]
def layer(seed):
    R = random.Random(seed)
    w = [R.uniform(-1, 1) for _ in range(N)]
    b0 = b1 = b2 = 0.0; pink = []
    for s in w:
        b0 = 0.99765 * b0 + s * 0.0990460; b1 = 0.96300 * b1 + s * 0.2965164; b2 = 0.57000 * b2 + s * 1.0526913
        pink.append(b0 + b1 + b2 + s * 0.1848)
    br, acc = [], 0.0
    for s in w: acc = acc * 0.995 + s * 0.1; br.append(acc)
    u = lambda i: i / N
    # A: aire que sube (banda ancha 250 Hz → 9 kHz)
    A = norm(svf(pink, lambda i: 250 * (36 ** (u(i) ** 1.2)), 1.2, "bp"))
    A = [v * (u(i) ** 2.0) for i, v in enumerate(A)]
    # B: platillo invertido (agudos > 6 kHz, sube muy al final)
    B = norm(svf(w, lambda i: 6500, 1.0, "hp"))
    B = [v * (u(i) ** 4.5) for i, v in enumerate(B)]
    # C: retumbe grave con pulso que acelera (3 → 18 Hz)
    C = norm(svf(br, lambda i: 110 + 90 * u(i), 1.0, "lp"))
    C = [v * (u(i) ** 1.4) * (0.55 + 0.45 * math.sin(2 * math.pi * (3 * i / SR + 7.5 * (i / SR) ** 2 / T))) for i, v in enumerate(C)]
    mix = [0.55 * a + 0.35 * b + 0.8 * c for a, b, c in zip(A, B, C)]
    fade = int(0.025 * SR)
    for k in range(fade): mix[N - 1 - k] *= k / fade
    return mix
L, Rr = layer(11), layer(29)
pk = max(max(abs(v) for v in L), max(abs(v) for v in Rr))
with wave.open(sys.argv[1], "wb") as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR)
    f.writeframes(b"".join(struct.pack("<hh", int(l / pk * 30000), int(r / pk * 30000)) for l, r in zip(L, Rr)))
