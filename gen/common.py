import math, random, subprocess, os, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

W, H, FPS, SR = 720, 1280, 30, 44100
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
_fc = {}
def F(s):
    s = int(s)
    if s not in _fc: _fc[s] = ImageFont.truetype(FB, s)
    return _fc[s]

PALETTES = {
    "neon": [(255, 60, 80), (60, 150, 255), (60, 230, 120), (255, 210, 50), (190, 90, 255), (255, 140, 40)],
    "pastel": [(255, 140, 160), (130, 190, 255), (140, 235, 170), (255, 225, 120), (205, 160, 255), (255, 180, 120)],
    "sunset": [(255, 94, 98), (255, 160, 60), (255, 220, 90), (240, 80, 170), (130, 90, 230), (60, 200, 220)],
}
CRF = "25"
VF = []
BGS = [(6, 6, 14), (10, 4, 18), (2, 10, 16), (14, 8, 4), (4, 4, 4)]

def ctext(d, y, s, fnt, fill, x=None):
    tw = d.textlength(s, font=fnt)
    if x is None and tw > W - 40:
        fnt = F(fnt.size * (W - 40) / tw); tw = d.textlength(s, font=fnt)
    d.text(((W - tw) / 2 if x is None else x - tw / 2, y), s, font=fnt, fill=fill)

def glow_add(img, glow, r=12):
    img = ImageChops.add(img, glow.filter(ImageFilter.GaussianBlur(r)))
    return ImageChops.add(img, glow)

def scale(c, k): return tuple(max(0, min(255, int(v * k))) for v in c)
def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3

class Writer:
    def __init__(self, path):
        self.path = path; self.tmp = path + ".tmp.mp4"
        self.p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                                   "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                                   "-crf", CRF, "-pix_fmt", "yuv420p"] + VF + [self.tmp], stdin=subprocess.PIPE)
        self.n = 0
    def add(self, img): self.p.stdin.write(img.tobytes()); self.n += 1
    def finish(self, audio):
        self.p.stdin.close(); assert self.p.wait() == 0
        wav = self.path + ".wav"
        a = np.tanh(audio) * 0.85
        with wave.open(wav, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
        out = self.path + ".mux.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", self.tmp, "-i", wav, "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "96k", "-shortest", out], check=True)
        os.remove(self.tmp); os.remove(wav); os.rename(out, self.path)

class Audio:
    def __init__(self, dur): self.a = np.zeros(int(SR * (dur + 2)))
    def _put(self, t, tone):
        i0 = int(t * SR)
        if i0 < 0 or i0 >= len(self.a): return
        seg = self.a[i0:i0 + len(tone)]; seg += tone[:len(seg)]
    def beep(self, t, f, dur=0.08, vol=0.18, decay=45):
        tt = np.arange(int(SR * dur)) / SR
        self._put(t, np.sin(2 * np.pi * f * tt) * np.exp(-tt * decay) * vol)
    def chord(self, t, f, vol=0.15):
        tt = np.arange(int(SR * 0.6)) / SR
        self._put(t, sum(np.sin(2 * np.pi * f * m * tt) for m in (1, 1.25, 1.5)) * np.exp(-tt * 5) * vol)
    def drop(self, t, vol=0.35):
        tt = np.arange(int(SR * 0.5)) / SR
        self._put(t, np.sin(2 * np.pi * (300 - 200 * tt) * tt) * np.exp(-tt * 5) * vol)
    def crack(self, t, vol=0.3):
        n = int(SR * 0.15); rng = np.random.default_rng(int(t * 1000))
        self._put(t, rng.uniform(-1, 1, n) * np.exp(-np.arange(n) / SR * 30) * vol)
    def fanfare(self, t):
        for q, fq in enumerate([523, 659, 784, 1046]):
            tt = np.arange(int(SR * 0.7)) / SR
            self._put(t + q * 0.15, np.sin(2 * np.pi * fq * tt) * np.exp(-tt * 3) * 0.25)
    def tick(self, t): self.beep(t, 1800, 0.03, 0.08, 120)

def confetti(rnd, cols, n=140):
    return [(rnd.uniform(0, W), rnd.uniform(-400, 0), rnd.uniform(150, 350), rnd.choice(cols), rnd.uniform(0, 6)) for _ in range(n)]

def draw_confetti(d, conf, dt, t):
    for (cx, cy, sp, c, ph) in conf:
        y = cy + sp * dt; x = cx + 20 * math.sin(t * 3 + ph)
        d.rectangle((x, y, x + 10, y + 16), fill=c)

def watermark(d):
    ctext(d, 1215, "@randomania.tr", F(24), (110, 110, 130))
