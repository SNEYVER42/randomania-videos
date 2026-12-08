# Generic episode renderer: scene images + narration + cfg.json -> mp4.
# usage: python render.py timings.json narration.mp3 out.mp4   (cfg.json and img/ next to this file)
import json, math, subprocess, sys, wave, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance

HERE = sys.path[0]
W, H, FPS = 1080, 1920, 30
FA, FP = HERE + "/Anton-Regular.ttf", HERE + "/Poppins-Bold.ttf"
COL = {"y": (255, 214, 0), "w": (255, 255, 255), "g": (46, 184, 92), "r": (225, 48, 56), "k": (12, 14, 22), "o": (255, 120, 20), "b": (40, 110, 230)}
YEL, WHT = COL["y"], COL["w"]
cfg = json.load(open(HERE + "/cfg.json"))
tim = json.load(open(sys.argv[1]))
lines, DUR = tim["lines"], tim["dur"] + 2.2
LAST = len(lines) - 1; BLACK = 0.5; sL = lines[LAST]["start"]
def font(p, s): return ImageFont.truetype(p, s)
fCap, fTop, fBtn, fTag = font(FA, 118), font(FP, 34), font(FA, 72), font(FA, 54)

def cover(path):
    im = Image.open(path).convert("RGB")
    sc = max(W * 1.18 / im.width, H * 1.18 / im.height)
    return im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
NI = len(cfg["focus"])
imgs = [cover(f"{HERE}/img/s{i:02d}.jpg") for i in range(NI)]
SHOTS = cfg["shots"] + [[LAST, 0, cfg["final_img"]]]
ST = [0 if k == 0 else lines[s[0]]["start"] + (lines[s[0]]["end"] - lines[s[0]]["start"]) * s[1] for k, s in enumerate(SHOTS)]
GEC = lines[cfg["gec_line"]]["start"]
DARK = cfg.get("dark_line")  # line during which the picture fades to near-black

def frame_bg(i, t0, t1, t, strong):
    im = imgs[i]; p = min(max((t - t0) / max(t1 - t0, .1), 0), 1)
    z = 1.0 + (0.32 * p ** 1.5 if strong else 0.12 * p)
    cw, ch = im.width / z, im.height / z; fx, fy = cfg["focus"][i]
    x = (im.width - cw) * (0.5 + (fx - 0.5) * p); y = (im.height - ch) * (0.5 + (fy - 0.5) * p)
    return im.crop((int(x), int(y), int(x + cw), int(y + ch))).resize((W, H), Image.BILINEAR)
def stroke_text(d, xy, txt, f, fill, sw=8):
    d.text(xy, txt, font=f, fill=fill, stroke_width=sw, stroke_fill=(0, 0, 0), anchor="mm")
def pill(d, cx, cy, w, h, col, txt, f, tc=WHT, outline=None):
    d.rounded_rectangle((cx - w/2, cy - h/2, cx + w/2, cy + h/2), radius=h/2, fill=col, outline=outline, width=6)
    d.text((cx, cy + 2), txt, font=f, fill=tc, anchor="mm")
def up(w): return w.replace('i', 'İ').upper()

words = []
for L in lines:
    ws = L["text"].split(); tot = sum(len(w) + 2 for w in ws); t = L["start"]; span = L["end"] - L["start"]
    for w in ws:
        dt = span * (len(w) + 2) / tot; words.append((t, t + dt, up(w.strip('.,?:!"')))); t += dt
KEY = set(cfg["keys"])

def draw(t):
    if sL - BLACK <= t < sL: return Image.new("RGB", (W, H))
    k = max(j for j in range(len(SHOTS)) if t >= ST[j] or j == 0); i = SHOTS[k][2]
    t0 = ST[k]; t1 = ST[k + 1] if k + 1 < len(SHOTS) else DUR
    fr = frame_bg(i, t0, t1, t, i in cfg.get("strong", []))
    if random.random() < (0.08 if i in cfg.get("flicker", []) else 0.02):
        fr = ImageEnhance.Brightness(fr).enhance(0.75)
    if DARK is not None and lines[DARK]["start"] <= t < sL - BLACK:
        p = (t - lines[DARK]["start"]) / max(sL - BLACK - lines[DARK]["start"], .1)
        fr = ImageEnhance.Brightness(fr).enhance(max(1 - p * 1.1, 0.08))
    shake = 0
    if k == 1 and t - t0 < 0.4: shake = 10
    if abs(t - GEC) < 0.6: shake = 16
    if shake:
        dx, dy = random.randint(-shake, shake), random.randint(-shake, shake)
        fr = fr.transform((W, H), Image.AFFINE, (1, 0, dx, 0, 1, dy))
        if random.random() < .35:
            r, g, b = fr.split(); fr = Image.merge("RGB", (r.transform((W, H), Image.AFFINE, (1, 0, 14, 0, 1, 0)), g, b))
    d = ImageDraw.Draw(fr, "RGBA")
    d.rectangle((0, 0, W, 150), fill=(0, 0, 0, 90))
    stroke_text(d, (W/2, 95), cfg["label"], fTop, WHT, sw=3)
    d.rectangle((0, H - 10, W * min(t / DUR, 1), H), fill=YEL)
    for p in cfg.get("pills", []):  # {"line": n, "text": "...", "col": "r", "y": 420}
        L = lines[p["line"]]
        if L["start"] + p.get("delay", 0) <= t < L["end"]:
            n = len(p["text"]); pill(d, W/2, p.get("y", 420), min(980, max(300, 60 * n)), 110, COL[p.get("col", "k")], p["text"], fBtn if n <= 14 else font(FA, int(72 * 14 / n)), tc=COL[p.get("tc", "w")], outline=WHT)
    if k == len(SHOTS) - 1:
        (a, ca), (b, cb) = cfg["final"]
        pill(d, W/2, 1130, 600, 120, COL[ca], a, fBtn, outline=WHT)
        pill(d, W/2, 1280, 600, 120, COL[cb], b, fBtn, outline=WHT)
        if t > sL + 3: pill(d, W/2, 1410, 330, 70, (230, 30, 90), "+ TAKİP ET", font(FA, 42))
    cur = [w for w in words if w[0] <= t < w[1] + .08]
    if cur and t < lines[LAST]["end"]:
        w = cur[-1][2]; col = YEL if w in KEY else WHT
        stroke_text(d, (W/2, 1520), w, fCap if len(w) <= 10 else font(FA, int(118 * 10 / len(w))), col, sw=10)
    return fr

n = int(DUR * FPS)
p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                      "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "/tmp/v.mp4"], stdin=subprocess.PIPE)
for j in range(n): p.stdin.write(draw(j / FPS).tobytes())
p.stdin.close(); p.wait()

# quiet sound bed (user asked: no hiss, effects low)
SR = 44100; N = int(DUR * SR); tt = np.arange(N) / SR; rng = np.random.default_rng(3)
a = 0.06 * (np.sin(2*np.pi*55*tt) + .5*np.sin(2*np.pi*82.4*tt)); a[int((sL - BLACK) * SR):] = 0
def add(sig, at):
    i0 = int(at * SR); seg = sig[:max(0, N - i0)]; a[i0:i0 + len(seg)] += seg
def env(x, att, rel):
    e = np.ones(len(x)); A, R = int(att*SR), int(rel*SR); e[:A] = np.linspace(0, 1, A); e[-R:] = np.linspace(1, 0, R); return x * e
for s in ST[1:-1]:  # soft low whoosh on cuts
    q = np.arange(int(.4*SR))/SR; add(env(np.sin(2*np.pi*(90 - 60*q)*q) * .15, .1, .25), s - .1)
q = np.arange(int(.5*SR))/SR; add(env(np.sin(2*np.pi*70*q) * np.exp(-q*6) * .5, .005, .3), GEC - .05)  # hit
for j in range(cfg.get("knocks", 0)):  # knocks on knock line
    q = np.arange(int(.15*SR))/SR; add(np.sin(2*np.pi*110*q) * np.exp(-q*30) * .6, lines[cfg["knock_line"]]["end"] - .9 + j * .35)
q = tt[:int(1.5*SR)]; add(env(np.sin(2*np.pi*40*q) * .35, .01, 1.2), sL - BLACK)  # boom into black
a = np.clip(a, -1, 1)
with wave.open("/tmp/bed.wav", "w") as wv:
    wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes((a * 32767).astype(np.int16).tobytes())
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "/tmp/v.mp4", "-i", sys.argv[2], "-i", "/tmp/bed.wav", "-filter_complex",
    "[1:a]adelay=150:all=1,volume=1.7[n];[2:a]volume=0.3[b];[n][b]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.95[a]",
    "-map", "0:v", "-map", "[a]", "-vf", "scale=1440:2560:flags=lanczos", "-c:v", "libx264", "-preset", "slow", "-b:v", "16M", "-maxrate", "20M", "-bufsize", "32M", "-profile:v", "high", "-level", "5.1", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ac", "2", "-t", str(DUR), "-movflags", "+faststart", sys.argv[3]], check=True)
print("rendered", sys.argv[3], DUR)
