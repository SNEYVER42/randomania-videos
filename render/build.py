# Randomania r8 episode builder: 10 Gemini stills -> Ken Burns 2K + captions + hook + A/B card, mixed audio, CBR 16M.
# usage: python3 build.py <key> [stills t1,t2,...]
import json, multiprocessing as mp, os, subprocess, sys, re, threading, wave, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
from cfg import EP

W, H, FPS, D = 1440, 2560, 30, 0.0
k = sys.argv[1]; C = EP[k]; HERE = __import__("os").path.dirname(__import__("os").path.abspath(__file__)); ROOT = f"{HERE}/{k}"
F = f"{HERE}/Anton-Regular.ttf"
font = lambda s: ImageFont.truetype(F, s)

# ---------- audio + caption alignment ----------
def read_wav(p):
    w = wave.open(p); n = w.getnframes(); x = np.frombuffer(w.readframes(n), np.int16).astype(np.float32) / 32768
    if w.getnchannels() == 2: x = x.reshape(-1, 2).mean(1)
    return x, w.getframerate()
voice, SR = read_wav(f"{ROOT}/voice.wav")
fr = int(SR * .02); env = np.sqrt(np.convolve(voice ** 2, np.ones(fr) / fr, "same"))[::fr]
on = env > max(0.01, env.max() * 0.05)
# voiced segments (merge gaps < 0.12 s)
segs, i = [], 0
while i < len(on):
    if on[i]:
        j = i
        while j < len(on) and on[j]: j += 1
        segs.append([i * .02, j * .02]); i = j
    else: i += 1
m = []
for s in segs:
    if m and s[0] - m[-1][1] < .12: m[-1][1] = s[1]
    else: m.append(s)
segs = [s for s in m if s[1] - s[0] > .06]
words = C["text"].split()
# pauses: gaps between segments; assign each gap to the punctuation boundary closest in proportional time
chars = np.array([len(w) + 1 for w in words], float); cum = np.concatenate([[0], np.cumsum(chars)])
voiced = sum(b - a for a, b in segs)
def v2t(v):  # voiced-time -> real time
    for a, b in segs:
        if v <= b - a: return a + v
        v -= b - a
    return segs[-1][1]
gaps = []; acc = 0
for (a, b), (c, d) in zip(segs, segs[1:]):
    acc += b - a; gaps.append((acc, b, c))  # voiced position of gap, gap start, gap end
punct = [i + 1 for i, w in enumerate(words[:-1]) if w[-1] in ".,:?!;"]
from cfg import ANCH
def _wi(tok):
    return next(i for i, w in enumerate(words) if w.strip(".,:?!;") == tok)
bounds = {0: segs[0][0], len(words): segs[-1][1]}
for tok, ta in zip(("A", "B", "Yorumlara"), ANCH[k]):
    bounds[_wi(tok)] = (ta + .15 - .3, ta + .15)
used = set(bounds)
for vpos, gs, ge in sorted(gaps, key=lambda g: -(g[2] - g[1])):
    if ge - gs < .18: continue
    est = vpos / voiced * cum[-1]
    lo = max([q for q in used if (bounds[q][1] if isinstance(bounds[q], tuple) else bounds[q]) <= gs] + [0])
    hi = min([q for q in used if (bounds[q][0] if isinstance(bounds[q], tuple) else bounds[q]) >= ge] + [len(words)])
    cand = [p for p in punct if p not in used and lo < p < hi]
    if not cand: break
    p = min(cand, key=lambda p: abs(cum[p] - est))
    if abs(cum[p] - est) > 25: continue
    used.add(p); bounds[p] = (gs, ge)
keys = sorted(bounds); W_T = [None] * len(words)
for a, b in zip(keys, keys[1:]):
    t0 = bounds[a][1] if isinstance(bounds[a], tuple) else bounds[a]
    t1 = bounds[b][0] if isinstance(bounds[b], tuple) else bounds[b]
    tot = cum[b] - cum[a]
    for i in range(a, b):
        W_T[i] = (t0 + (t1 - t0) * (cum[i] - cum[a]) / tot, t0 + (t1 - t0) * (cum[i + 1] - cum[a]) / tot)
END = segs[-1][1] + 1.2
# word index helpers
def widx(tok, n=1):
    c = 0
    for i, w in enumerate(words):
        if w.strip(".,:?!;").lower() == tok.lower():
            c += 1
            if c == n: return i
    raise KeyError(tok)
TA = W_T[widx("A")][0]; TB = W_T[widx("B")][0]; TY = W_T[widx("Yorumlara")][0]

MIDT = [(W_T[widx(w, n)][0], txt) for w, n, txt in C.get("mid", [])]
over = lambda x: 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2  # easeOutBack: overshoot, then settle
# ---------- picture ----------
cache = {}
def base(n):
    if n not in cache:
        p = sorted(glob.glob(f"{ROOT}/s{n:02d}.*"))[0]
        im = Image.open(p).convert("RGB")
        if k == "muze" and n == 5: im = im.crop((int(im.width * .1), int(im.height * .08), int(im.width * .9), int(im.height * .84)))  # hide "STATIC" label
        s = max(W / im.width, H / im.height) * 1.0
        cache[n] = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    return cache[n]
import glob
NIMG = len(glob.glob(f"{ROOT}/s[0-9][0-9].*"))
starts = [0.0] + [W_T[i][0] for i in range(1, widx("A")) if words[i - 1][-1] in ".:?!"]
# pick NIMG-1 cut points spread over sentence starts (merge if too many); last image runs into the A/B card
if len(starts) > NIMG:
    idx = np.round(np.linspace(0, len(starts) - 1, NIMG)).astype(int); starts = [starts[i] for i in idx]
SH = [(s, i + 1) for i, s in enumerate(starts)]
if len(SH) < NIMG: SH.append((TA, len(SH) + 1))
def shot(t):
    i = max(j for j, s in enumerate(SH) if s[0] <= t)
    return i, SH[i][0], (SH[i + 1][0] if i + 1 < len(SH) else END)
ease = lambda x: x * x * (3 - 2 * x)
def kb(t):
    i, t0, t1 = shot(t); n = SH[i][1]; im = base(n)
    u = ease(min(1, (t - t0) / max(.01, t1 - t0)))
    # shot moves rotate so not every image zooms: still, pan, slow push, still, vertical pan
    mv = ("still", "pan", "push", "still", "tilt")[i % 5]
    z = {"still": 1.04, "pan": 1.08, "tilt": 1.08, "push": 1.0 + .08 * u}[mv]
    for th, _ in MIDT:  # zoom punch on each mid hook
        if 0 <= t - th < .35: z *= 1 + .05 * (1 - (t - th) / .35) ** 2
    cw, ch = W / z, H / z
    dx = {"pan": (u - .5) * (im.width - cw) * .9 * (1 if i % 2 else -1)}.get(mv, 0)
    dy = {"tilt": (u - .5) * (im.height - ch) * .9}.get(mv, 0)
    cx = min(max(im.width / 2 + dx, cw / 2), im.width - cw / 2); cy = min(max(im.height / 2 + dy, ch / 2), im.height - ch / 2)
    # sub-pixel affine sample: integer crops made the picture shake while moving
    s = cw / W
    f = im.transform((W, H), Image.AFFINE, (s, 0, cx - cw / 2, 0, s, cy - ch / 2), Image.BICUBIC)
    if t - t0 < .22 and i > 0:  # whip: previous shot slides out left, new one in from right
        x = ease((t - t0) / .22); prev = kb(t0 - 1 / FPS); g = Image.new("RGB", (W, H))
        g.paste(prev, (-round(x * W), 0)); g.paste(f, (round((1 - x) * W), 0)); f = g
    return f
rng = np.random.default_rng(1)
SCAN = None
def vhs(f, t):
    global SCAN
    a = np.asarray(f).astype(np.int16)
    a = (a * [0.92, 0.9, 0.85] + [14, 10, 18]).astype(np.int16)          # washed-out tint
    a[:, :, 0] = np.roll(a[:, :, 0], 4, 1)                                  # chroma bleed
    if SCAN is None: SCAN = (np.arange(H) % 6 < 2)[:, None] * 18
    a -= SCAN[:, :, None].astype(np.int16)
    y = int((t * 37 % 1) * H); a[y:y + 30] += 25                            # tracking band
    a += np.random.default_rng(round(t * FPS)).integers(-10, 10, (H // 4, W // 4, 1)).repeat(4, 0).repeat(4, 1).astype(np.int16)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
def text(d, s, cx, cy, size, fill, maxw=1300, stroke=10):
    f = font(size)
    while d.textlength(s, font=f) > maxw and size > 30: size -= 4; f = font(size)
    d.text((cx, cy), s, font=f, fill=fill, anchor="mm", stroke_width=stroke, stroke_fill=(10, 10, 14))
chunks, cur = [], []
for i, w in enumerate(words):
    cur.append(i)
    if len(cur) == 3 or w[-1] in ".,?:!": chunks.append(cur); cur = []
if cur: chunks.append(cur)
def caption(d, t):
    # layout fixed per chunk with the base font; the active word grows in place, so nothing reflows or jumps
    if t >= TA + D - .05: return
    for c in chunks:
        c0, c1 = W_T[c[0]][0] + D, W_T[c[-1]][1] + D + .25
        if c0 <= t < c1:
            f = font(96); line = " ".join(words[i].upper() for i in c)
            while d.textlength(line, font=f) > 1300: f = font(f.size - 6)
            x = W / 2 - d.textlength(line, font=f) / 2; y = H * .74 + 30 * (1 - ease(min(1, (t - c0) / .15)))
            for i in c:
                s = words[i].upper(); a, b = W_T[i]; wl = d.textlength(s, font=f)
                g = ease(min(1, max(0, (t - a - D) / .1))) * (1 - ease(min(1, max(0, (t - b - D) / .1))))
                fa = font(round(f.size * (1 + .12 * g)))
                col = tuple(round(255 + (y2 - 255) * g) for y2 in (255, 214, 10))
                d.text((x + wl / 2, y), s, font=fa, fill=col, anchor="mm", stroke_width=9, stroke_fill=(10, 10, 14))
                x += d.textlength(s + " ", font=f)
            return
ACC = C.get("acc", (255, 70, 60))
def overlay(f, t):
    d = ImageDraw.Draw(f)
    d.rounded_rectangle((60, 150, 60 + 30 + d.textlength(C["badge"], font=font(54)) + 30, 250), 24, fill=(170, 30, 40))
    d.text((90, 200), C["badge"], font=font(54), fill=(255, 255, 255), anchor="lm")
    if t < 2.8:
        kk = min(1, t / .2); s = int(150 * (.8 + .2 * kk))
        text(d, C["hook"][0], W / 2, 470, s, (255, 255, 255)); text(d, C["hook"][1], W / 2, 650, s, ACC)
    caption(d, t)
    for th, txt in MIDT:
        if 0 <= t - th < 1.8:
            p = t - th; x = over(min(1, p / .35)); a = 1 if p < 1.5 else (1.8 - p) / .3
            fw = d.textlength(txt, font=font(110)) + 120; x0 = -fw + x * (W / 2 + fw / 2)
            band = Image.new("RGBA", (W, H)); bd = ImageDraw.Draw(band)
            bd.rounded_rectangle((x0, 420, x0 + fw, 600), 30, fill=(*ACC, int(235 * a)))
            bd.text((x0 + fw / 2, 510), txt, font=font(110), fill=(255, 255, 255, int(255 * a)), anchor="mm")
            f.paste(band, (0, 0), band); d = ImageDraw.Draw(f)
    if t >= TA + D - .05:
        a = min(1, (t - TA - D + .05) / .35)
        dim = Image.new("RGBA", (W, H), (6, 8, 20, int(175 * a))); f.paste(dim, (0, 0), dim); d = ImageDraw.Draw(f)
        text(d, "NE YAPARSIN?", W / 2, 560, 150, (255, 255, 255))
        for y, col, L, (t1, t2), ts in ((900, (74, 154, 255), "A", C["A"], TA), (1300, (255, 176, 32), "B", C["B"], TB)):
            if t < ts + D - .1: continue
            sx = round((1 - over(min(1, (t - ts - D + .1) / .4))) * (-1500 if L == "A" else 1500))
            card = Image.new("RGBA", (W, H)); cd = ImageDraw.Draw(card)
            cd.rounded_rectangle((90, y, 1350, y + 330), 44, fill=(0, 0, 0), outline=col, width=12)
            cd.rounded_rectangle((130, y + 80, 300, y + 250), 32, fill=col); text(cd, L, 215, y + 165, 130, (255, 255, 255), 160, 0)
            text(cd, t1, 820, y + 120, 110, (255, 255, 255), 960, 0); text(cd, t2, 820, y + 245, 62, (220, 220, 220), 980, 0)
            f.paste(card, (sx, 0), card); d = ImageDraw.Draw(f); continue
            d.rounded_rectangle((90, y, 1350, y + 330), 44, fill=(0, 0, 0), outline=col, width=12)
            d.rounded_rectangle((130, y + 80, 300, y + 250), 32, fill=col); text(d, L, 215, y + 165, 130, (255, 255, 255), 160, 0)
            text(d, t1, 820, y + 120, 110, (255, 255, 255), 960, 0); text(d, t2, 820, y + 245, 62, (220, 220, 220), 980, 0)
        if t >= TY + D: text(d, "YORUMA YAZ: A mı B mi?", W / 2, 1800, 100, (255, 214, 10)); text(d, "2. bölüm sizin seçiminizle", W / 2, 1940, 70, (255, 255, 255))
    return f
def frame(t):
    f = kb(t)
    if C.get("vhs"): f = vhs(f, t)
    return overlay(f, t)

# ---------- sound ----------
def write(p, y):
    w = wave.open(p, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
def make_audio():
    n = int(SR * END); t = np.arange(n) / SR; mus = np.zeros(n)
    ch = [(110, 130.8, 164.8), (98, 123.5, 146.8), (87.3, 110, 130.8), (98, 116.5, 146.8)]
    for i, c in enumerate(ch * 20):
        a = i * 4
        if a > END: break
        mk = (t >= a) & (t < a + 4.3); tt = t[mk] - a; e = np.minimum(1, tt / 1.0) * np.minimum(1, (4.3 - tt) / .8)
        for fq in c: mus[mk] += .2 * e * (np.sin(2 * np.pi * fq * tt) + .4 * np.sin(2 * np.pi * fq * 2.003 * tt))
    for kk in np.arange(TA - 8, TA, .85):  # heartbeat into the choice
        i = int((kk + D) * SR); m = int(.12 * SR); tt = np.arange(m) / SR
        if 0 < i < n - m: mus[i:i + m] += .8 * np.exp(-tt * 25) * np.sin(2 * np.pi * 55 * tt)
    sfx = np.zeros(n)
    for s, _ in SH[1:]:
        m = int(.45 * SR); x = rng.standard_normal(m); y = np.empty(m); z = 0
        for j, v in enumerate(x): z += .08 * (v - z); y[j] = z
        i = int(max(0, s + D - .25) * SR); sfx[i:i + m] += (y * np.sin(np.pi * np.linspace(0, 1, m)) ** 2 * 3)[:n - i]
    m = int(2.5 * SR); tt = np.arange(m) / SR; i = int((TA + D) * SR)
    sfx[i:i + m] += ((np.sin(2 * np.pi * 65 * tt) + .4 * np.sin(2 * np.pi * 98 * tt)) * np.exp(-tt * 1.4) * .9)[:n - i]
    write(f"{ROOT}/mus.wav", mus / max(1e-6, np.abs(mus).max()) * .9); write(f"{ROOT}/sfx.wav", sfx / max(1e-6, np.abs(sfx).max()) * .9)

_KARE = None
def _kare_ciz(i): return _KARE(i)
def paralel_yaz(kare, n, boru, parca=8):
    """kare(0..n-1) -> bytes; bütün çekirdeklerde çizilir, boruya sırayla yazılır. En çok 64 kare bellekte bekler."""
    global _KARE
    _KARE = kare; sira = threading.Semaphore(64)
    def isler():
        for i in range(n): sira.acquire(); yield i
    with mp.get_context("fork").Pool(os.cpu_count() or 2) as havuz:
        try:
            for i, b in enumerate(havuz.imap(_kare_ciz, isler(), chunksize=parca)):
                boru.write(b); sira.release()
                if i % 300 == 0: print(i, flush=True)
        finally: sira.release(n)  # hata olursa iş dağıtıcı kilitli kalmasın

if __name__ == "__main__":
    if len(sys.argv) > 2 and not sys.argv[2].endswith(".mp4"):
        for s in sys.argv[2].split(","): frame(float(s)).resize((540, 960)).save(f"{ROOT}/st_{s}.jpg", quality=80)
        print("TA", TA, "TB", TB, "END", END); sys.exit()
    make_audio()
    out = sys.argv[2] if len(sys.argv) > 2 and sys.argv[2].endswith(".mp4") else f"{HERE}/out_{k}.mp4"; tmp = out + ".part.mp4"
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", f"{ROOT}/voice.wav", "-i", f"{ROOT}/mus.wav", "-i", f"{ROOT}/sfx.wav", "-filter_complex",
        f"[1:a]loudnorm=I=-14:TP=-1.5,apad[v];[2:a]volume=0.04,apad[m];[3:a]volume=0.30,apad[s];[v][m][s]amix=inputs=3:duration=longest:normalize=0,alimiter=limit=0.9,atrim=0:{END:.2f}[a]",
        "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-b:v", "16M", "-minrate", "16M", "-maxrate", "16M", "-bufsize", "16M",
        "-x264-params", "nal-hrd=cbr", "-profile:v", "high", "-level", "5.1", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-pix_fmt", "yuv420p", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-ac", "2", "-movflags", "+faststart", tmp],
        stdin=subprocess.PIPE)
    paralel_yaz(lambda i: frame(i / FPS).tobytes(), int(END * FPS), p.stdin)
    p.stdin.close(); assert p.wait() == 0
    os.replace(tmp, out); print("ok", out, END)
