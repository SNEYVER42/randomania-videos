# Asansörün 13. katı — renders video from scene images + narration timings.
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
lines, DUR = tim["lines"], tim["dur"] + 2.2
NL = len(lines); LAST = NL - 1
BLACK = 0.5
sL = lines[LAST]["start"]

def font(p, s): return ImageFont.truetype(p, s)
fCap, fTop, fBtn, fSm, fTag = font(FA, 118), font(FP, 34), font(FA, 72), font(FP, 30), font(FA, 54)

def cover(path):
    im = Image.open(path).convert("RGB")
    sc = max(W * 1.18 / im.width, H * 1.18 / im.height)
    return im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
imgs = [cover(f"{HERE}/img/s{i:02d}.jpg") for i in range(7)]
# s00 enter, s01 panel, s02 door opens, s03 corridor, s04 red door, s05 close button, s06 eye
focus = [(.4,.5),(.45,.55),(.5,.35),(.5,.4),(.55,.38),(.45,.35),(.5,.48)]
# shots: (line, fraction of line where shot starts, image); first 5 s get 3 cuts
SHOTS = [(0,0,1),(0,.5,2),(1,0,0),(2,0,1),(3,0,2),(4,0,3),(5,0,4),(6,0,5),(7,0,6),(LAST,0,4)]
def shot_t(s): l = lines[s[0]]; return 0 if s == SHOTS[0] else l["start"] + (l["end"] - l["start"]) * s[1]
ST = [shot_t(s) for s in SHOTS]
ST[-1] = sL

def frame_bg(i, t0, t1, t, strong=False):
    im = imgs[i]; p = min(max((t - t0) / max(t1 - t0, .1), 0), 1)
    z = 1.0 + (0.32 * p ** 1.5 if strong else 0.12 * p)
    cw, ch = im.width / z, im.height / z
    fx, fy = focus[i]
    x = (im.width - cw) * (0.5 + (fx - 0.5) * p); y = (im.height - ch) * (0.5 + (fy - 0.5) * p)
    return im.crop((int(x), int(y), int(x + cw), int(y + ch))).resize((W, H), Image.BILINEAR)

def stroke_text(d, xy, txt, f, fill, sw=8, anchor="mm"):
    d.text(xy, txt, font=f, fill=fill, stroke_width=sw, stroke_fill=(0, 0, 0), anchor=anchor)
def pill(d, cx, cy, w, h, col, txt, f, tc=WHT, outline=None):
    d.rounded_rectangle((cx - w/2, cy - h/2, cx + w/2, cy + h/2), radius=h/2, fill=col, outline=outline, width=6)
    d.text((cx, cy + 2), txt, font=f, fill=tc, anchor="mm")

def up(w): return w.replace('i', 'İ').upper()
words = []
for li, L in enumerate(lines):
    ws = L["text"].replace("…", " ").split()
    tot = sum(len(w) + 2 for w in ws); t = L["start"]; span = L["end"] - L["start"]
    for w in ws:
        dt = span * (len(w) + 2) / tot
        words.append((t, t + dt, up(w.strip('.,?:"')), li)); t += dt
KEY = {"ÜÇÜNCÜ", "YOKTU", "AÇILDI", "YANLIŞ", "DÖRT", "AÇILIYOR", "ÜÇ", "KIRMIZI", "SİLUET", "KAPANMIYOR", "KORKUNÇ", "SANA", "GELİYOR", "İNERDİM", "KAÇARDIM", "YORUMLARA"}

def shot_at(t):
    for k in range(len(SHOTS) - 1, -1, -1):
        if t >= ST[k] - (BLACK if k == len(SHOTS) - 1 else 0): return k
    return 0

def draw(t):
    if sL - BLACK <= t < sL: return Image.new("RGB", (W, H))
    k = shot_at(t); i = SHOTS[k][2]
    t0 = ST[k]; t1 = ST[k + 1] if k + 1 < len(SHOTS) else DUR
    fr = frame_bg(i, t0, t1, t, strong=(i == 6))
    # fluorescent flicker everywhere, harder in corridor
    if random.random() < (0.10 if i in (3, 4) else 0.04):
        fr = ImageEnhance.Brightness(fr).enhance(0.72)
    shake = 0
    if k == 1 and t - t0 < 0.5: shake = 12          # door opens on the hook
    if i == 5: shake = 4                              # frantic button
    if abs(t - tim["gec"]) < 0.6: shake = 16
    if shake:
        dx, dy = random.randint(-shake, shake), random.randint(-shake, shake)
        fr = fr.transform((W, H), Image.AFFINE, (1, 0, dx, 0, 1, dy))
        if random.random() < .35:
            r, g, b = fr.split(); fr = Image.merge("RGB", (r.transform((W, H), Image.AFFINE, (1, 0, 14, 0, 1, 0)), g, b))
    d = ImageDraw.Draw(fr, "RGBA")
    d.rectangle((0, 0, W, 150), fill=(0, 0, 0, 90))
    stroke_text(d, (W/2, 95), "RANDOMANIA · ASANSÖRÜN 13. KATI · B1", fTop, WHT, sw=3)
    d.rectangle((0, H - 10, W * min(t / DUR, 1), H), fill=YEL)
    if k == 0: pill(d, W/2, 420, 420, 110, RED, "13 YOK", fBtn, outline=WHT)
    if k == 3: pill(d, W/2, 420, 520, 100, (12, 14, 22, 220), "12 → 14", fBtn, tc=YEL)
    if i == 3 and t - t0 > 1.0:
        for n, (x, y) in enumerate([(560, 640), (900, 640), (600, 800), (880, 800)]):
            if t - t0 > 1.0 + n * .35: pill(d, x, y, 130, 70, (150, 20, 26, 220), "13", fTag)
    if k == len(SHOTS) - 1:
        pill(d, W/2, 560, 600, 120, GRN, "İNERDİM", fBtn, outline=WHT)
        pill(d, W/2, 710, 600, 120, RED, "KAÇARDIM", fBtn, outline=WHT)
        if t > sL + 3: pill(d, W/2, 850, 330, 70, (230, 30, 90), "+ TAKİP ET", font(FA, 42))
    cur = [w for w in words if w[0] <= t < w[1] + .08]
    if cur and t < lines[LAST]["end"]:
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
drone[int((sL - BLACK) * SR):] = 0  # music cuts at the black beat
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
s10 = sL
d = np.arange(int(.9*SR))/SR                                          # elevator ding on door open
add(env((np.sin(2*np.pi*1320*d) + .5*np.sin(2*np.pi*1760*d)) * np.exp(-d*4) * .12, .005, .3), ST[1])
add(env(noise(1.2, .05) * .6, .05, .6), ST[1] + .1)                   # door slide
for k in range(5):                                                    # button clicks
    add(env(noise(.06, .5) * .5, .002, .04), L(6) + .2 + k * .45)
add(env(noise(1.0, .3) * .5, .01, .6), tim["gec"] - .1)               # hit
add(env(np.sin(2*np.pi*40*tt[:int(1.5*SR)]) * .4, .01, 1.2), s10 - BLACK)
a = np.clip(a, -1, 1)
with wave.open("/tmp/bed.wav", "w") as wv:
    wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes((a * 32767).astype(np.int16).tobytes())

subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "/tmp/v.mp4", "-i", sys.argv[2], "-i", "/tmp/bed.wav", "-filter_complex",
    "[1:a]adelay=150:all=1,volume=1.7[n];[2:a]volume=0.3[b];[n][b]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.95[a]",
    "-map", "0:v", "-map", "[a]", "-vf", "scale=1440:2560:flags=lanczos", "-c:v", "libx264", "-preset", "slow", "-b:v", "16M", "-maxrate", "20M", "-bufsize", "32M", "-profile:v", "high", "-level", "5.1", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ac", "2", "-t", str(DUR), "-movflags", "+faststart", sys.argv[3]], check=True)
print("rendered", sys.argv[3], DUR)
