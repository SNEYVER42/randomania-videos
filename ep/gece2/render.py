# Gece 03:00 Bölüm 2 — renders video from scene images + narration timings.
# usage: python render.py timings.json narration.mp3 out.mp4
import json, math, subprocess, sys, wave, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance

HERE = sys.path[0]
W, H, FPS = 1080, 1920, 30
FA = HERE + "/Anton-Regular.ttf"
FP = HERE + "/Poppins-Bold.ttf"
YEL, WHT, GRN, RED = (255, 214, 0), (255, 255, 255), (46, 184, 92), (225, 48, 56)

tim = json.load(open(sys.argv[1]))
lines, DUR = tim["lines"], tim["dur"] + 2.2  # tail for final buttons
BLACK = 0.5  # black beat before final scene
s10 = lines[10]["start"]

def font(p, s): return ImageFont.truetype(p, s)
fCap, fTop, fBtn, fSm, fTag = font(FA, 118), font(FP, 34), font(FA, 72), font(FP, 30), font(FA, 54)

def cover(path):
    im = Image.open(path).convert("RGB")
    sc = max(W * 1.18 / im.width, H * 1.18 / im.height)
    return im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
imgs = [cover(f"{HERE}/img/s{i:02d}.jpg") for i in range(11)]
# zoom target (fx,fy) per scene: where the slow push goes
focus = [(.6,.3),(.4,.45),(.5,.4),(.6,.35),(.5,.4),(.5,.45),(.65,.35),(.5,.6),(.5,.35),(.72,.38),(.5,.5)]

def frame_bg(i, t0, t1, t):
    im = imgs[i]; p = min(max((t - t0) / max(t1 - t0, .1), 0), 1)
    z = 1.0 + 0.12 * p
    if i == 9: z = 1.0 + 0.28 * p ** 1.6  # creep toward the silhouette
    cw, ch = W * 1.18 / z * (im.width / (W * 1.18)), H * 1.18 / z * (im.height / (H * 1.18))
    cw, ch = im.width / z, im.height / z
    fx, fy = focus[i]
    x = (im.width - cw) * (0.5 + (fx - 0.5) * p); y = (im.height - ch) * (0.5 + (fy - 0.5) * p)
    return im.crop((int(x), int(y), int(x + cw), int(y + ch))).resize((W, H), Image.BILINEAR)

def stroke_text(d, xy, txt, f, fill, sw=8, anchor="mm"):
    d.text(xy, txt, font=f, fill=fill, stroke_width=sw, stroke_fill=(0, 0, 0), anchor=anchor)

def pill(d, cx, cy, w, h, col, txt, f, tc=WHT, outline=None):
    d.rounded_rectangle((cx - w/2, cy - h/2, cx + w/2, cy + h/2), radius=h/2, fill=col, outline=outline, width=6)
    d.text((cx, cy + 2), txt, font=f, fill=tc, anchor="mm")

# word timings: spread each line's words over its span by character weight
words = []
for li, L in enumerate(lines):
    ws = L["text"].replace("…", " ").replace("...", " ").split()
    tot = sum(len(w) + 2 for w in ws); t = L["start"]; span = L["end"] - L["start"]
    for w in ws:
        dt = span * (len(w) + 2) / tot
        words.append((t, t + dt, w.strip('.,?"').replace('i','İ').upper(), li)); t += dt
KEY = {"GİDELİM", "KİMSEYE", "BOMBOŞTU", "ARALIKTI", "BUZ", "SAATLE", "KELİME", "YAZI", "TELEFON", "ÇALIYORDU", "KENDİ", "GEÇ", "KALDIN", "ARKAMDAN", "KAÇAYIM", "YORUMLARA"}

def scene_at(t):
    for i in range(10, -1, -1):
        if t >= lines[i]["start"] - (BLACK if i == 10 else 0): return i
    return 0

def draw(t):
    i = scene_at(t)
    if s10 - BLACK <= t < s10: return Image.new("RGB", (W, H))
    t0 = lines[i]["start"]; t1 = lines[i + 1]["start"] if i < 10 else DUR
    if i == 0: t0 = 0
    fr = frame_bg(i, t0, t1, t)
    if i in (4, 5, 6):  # flashlight flicker
        fl = 1.0 - (0.22 if random.random() < 0.06 else 0) - 0.04 * math.sin(t * 23)
        fr = ImageEnhance.Brightness(fr).enhance(fl)
    shake = 0
    if i == 7 and t - t0 < 1.2: shake = 10
    if i == 8 and abs(t - tim.get("gec", t0 + 2.2)) < 0.6: shake = 16
    if shake:
        dx, dy = random.randint(-shake, shake), random.randint(-shake, shake)
        fr = fr.transform((W, H), Image.AFFINE, (1, 0, dx, 0, 1, dy))
        if random.random() < .35:  # glitch: shifted red channel
            r, g, b = fr.split(); fr = Image.merge("RGB", (r.transform((W, H), Image.AFFINE, (1, 0, 14, 0, 1, 0)), g, b))
    # vignette-ish darken top band for label
    d = ImageDraw.Draw(fr, "RGBA")
    d.rectangle((0, 0, W, 150), fill=(0, 0, 0, 90))
    stroke_text(d, (W/2, 95), "GECE 03:00 · BÖLÜM 2", fTop, WHT, sw=3)
    # progress bar
    d.rectangle((0, H - 10, W * min(t / DUR, 1), H), fill=YEL)
    # scene overlays
    if i == 0:
        d.text((W/2, 520), "ÇOĞUNLUK SEÇTİ", font=fTag, fill=WHT, anchor="mm", stroke_width=5, stroke_fill=(0,0,0))
        pill(d, W/2, 640, 560, 120, GRN, "GİDELİM  ✓" if False else "GİDELİM", fBtn, outline=WHT)
        pill(d, W/2, 790, 460, 90, (120, 30, 34, 200), "GİTMEYELİM", font(FA, 52), tc=(220,200,200))
    if i == 2: pill(d, W/2, 1430, 560, 84, (12, 14, 22, 220), "ESKİ LİMAN CAD.", fTag, tc=YEL)
    if i == 3: pill(d, W/2, 1430, 620, 84, (190, 30, 40, 230), "NO:13 · BODRUM KAT", fTag)
    if i == 7:
        d.rounded_rectangle((70, 230, W - 70, 430), radius=36, fill=(14, 16, 24, 235), outline=(70, 72, 84), width=4)
        pulse = 1 + 0.08 * math.sin(t * 12)
        r = 58 * pulse; d.ellipse((165 - r, 330 - r, 165 + r, 330 + r), fill=GRN)
        d.text((260, 300), "BEN", font=font(FA, 84), fill=WHT, anchor="lm")
        d.text((262, 378), "Gelen arama · Kendi numaran", font=fSm, fill=(190, 190, 200), anchor="lm")
    if i == 8 or i == 9:
        for k in range(28):  # voice waveform
            h = 18 + 60 * abs(math.sin(t * 9 + k * .7) * math.sin(k * .37 + t * 3))
            x = 150 + k * 28; d.rounded_rectangle((x, 300 - h/2, x + 12, 300 + h/2), radius=6, fill=(170, 210, 255, 230))
    if i == 10:
        a = min((t - s10) / .4, 1)
        pill(d, W/2, 560, 600, 120, GRN, "ARKANA BAK", fBtn, outline=WHT)
        pill(d, W/2, 710, 600, 120, RED, "KAÇ", fBtn, outline=WHT)
        if t > lines[10]["start"] + 3: pill(d, W/2, 850, 330, 70, (230, 30, 90), "+ TAKİP ET", font(FA, 42))
        if t > lines[10]["end"] - .3:
            stroke_text(d, (W/2, 1700), "Duvardaki farklı saati gördün mü? 👀"[:-2], fSm, YEL, sw=3)
            stroke_text(d, (W/2, 1750), "Bölüm 1 profilde", fSm, WHT, sw=3)
    # word caption
    cur = [w for w in words if w[0] <= t < w[1] + .08]
    if cur and not (i == 10 and t > lines[10]["end"]):
        w = cur[-1][2]; col = YEL if w in KEY else WHT
        f = fCap if len(w) <= 10 else font(FA, int(118 * 10 / len(w)))
        stroke_text(d, (W/2, 1520), w, f, col, sw=10)
    return fr

# ---- render frames
n = int(DUR * FPS)
p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                      "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "/tmp/v.mp4"], stdin=subprocess.PIPE)
for k in range(n): p.stdin.write(draw(k / FPS).tobytes())
p.stdin.close(); p.wait()

# ---- procedural sound bed: drone + scene sfx
SR = 44100; N = int(DUR * SR); tt = np.arange(N) / SR; rng = np.random.default_rng(3)
a = np.zeros(N)
drone = 0.10 * (np.sin(2*np.pi*55*tt) + .6*np.sin(2*np.pi*55.7*tt) + .3*np.sin(2*np.pi*82.4*tt)) * (0.6 + 0.4*np.minimum(tt / DUR * 1.4, 1))
drone[int((s10 - BLACK) * SR):] = 0  # music cuts at the black beat
a += drone
def add(sig, at):
    i0 = int(at * SR); seg = sig[:max(0, N - i0)]; a[i0:i0 + len(seg)] += seg
def noise(sec, lp=0.02):
    x = rng.standard_normal(int(sec * SR)); y = np.zeros_like(x); v = 0
    for k in range(len(x)): v += lp * (x[k] - v); y[k] = v
    return y
def env(x, att=.3, rel=.5):
    e = np.ones(len(x)); A, R = int(att*SR), int(rel*SR); e[:A] = np.linspace(0,1,A); e[-R:] = np.linspace(1,0,R); return x * e
L = lambda k: lines[k]["start"]
add(env(noise(L(4) - L(2), .01) * 1.2, .8, 1), L(2))                       # wind + harbor
for k in range(14):                                                        # drips in basement
    at = L(4) + 0.3 + k * 1.1 + rng.uniform(0, .5)
    d = np.exp(-np.arange(int(.12*SR))/SR*40) * np.sin(2*np.pi*(900 - np.arange(int(.12*SR))/SR*2500)*np.arange(int(.12*SR))/SR)
    if at < s10 - BLACK: add(d * .18, at)
cr = np.arange(int(1.4*SR))/SR                                             # door creak
add(env(np.sign(np.sin(2*np.pi*(180 + 60*np.sin(cr*7))*cr)) * .05 * (rng.random(len(cr)) > .3), .1, .4), L(3) + .6)
for k in range(4):                                                         # phone buzz + ring
    b = np.arange(int(.45*SR))/SR; add(env(np.sin(2*np.pi*150*b) * np.sign(np.sin(2*np.pi*12*b)) * .12, .02, .05), L(7) + k * .9)
    add(env((np.sin(2*np.pi*880*b) + np.sin(2*np.pi*660*b)) * .05, .02, .1), L(7) + k * .9 + .1)
add(env(noise(1.0, .3) * .5, .01, .6), tim.get("gec", L(8) + 2.2) - .1)  # hit on "geç kaldın"
add(env(np.sin(2*np.pi*40*tt[:int(1.5*SR)]) * .4, .01, 1.2), s10 - BLACK) # sub boom into black
a = np.clip(a, -1, 1)
with wave.open("/tmp/bed.wav", "w") as wv:
    wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes((a * 32767).astype(np.int16).tobytes())

subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "/tmp/v.mp4", "-i", sys.argv[2], "-i", "/tmp/bed.wav", "-filter_complex",
    "[1:a]adelay=150:all=1,volume=1.7[n];[2:a]volume=0.8[b];[n][b]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.95[a]",
    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ac", "2", "-t", str(DUR), "-movflags", "+faststart", sys.argv[3]], check=True)
print("rendered", sys.argv[3], DUR)
