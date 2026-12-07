"""1080x1920 anlatımlı video motoru: ses zamanlamasından kelime tahmini, sesle eşzamanlı altyazı, sahne sistemi."""
import json, math, re, random, subprocess, os, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

W, H, FPS, SR = 1080, 1920, 30, 44100
FONTS = {
    "poppins": "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf",
    "anton": "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf",
    "archivo": "/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf",
    "comic": "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf",
    "dejavu": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "dejavur": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "mono": "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
}
_fc = {}
def F(size, name="poppins"):
    key = (name, int(size))
    if key not in _fc: _fc[key] = ImageFont.truetype(FONTS[name], int(size))
    return _fc[key]

def ease(x): x = max(0., min(1., x)); return 1 - (1 - x) ** 3
def eio(x): x = max(0., min(1., x)); return x * x * (3 - 2 * x)
def lerp(a, b, k): return a + (b - a) * k
def mix(c1, c2, k): return tuple(int(lerp(a, b, k)) for a, b in zip(c1, c2))
def scale(c, k): return tuple(max(0, min(255, int(v * k))) for v in c)
def tupper(s): return s.replace("i", "İ").replace("ı", "I").upper()

def ctext(d, y, s, fnt, fill, x=None, stroke=0, sfill=(0, 0, 0), anchor="ma"):
    d.text((W / 2 if x is None else x, y), s, font=fnt, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sfill)

def load_segs(path, name):
    for line in open(path):
        if line.startswith(name):
            dur = float(line.split()[1])
            sil = [tuple(map(float, m)) for m in re.findall(r"\[([\d.]+) ([\d.]+) \]", line)]
            return dur, sil
    raise KeyError(name)

def word_times(text, dur, sil, lead=0.0):
    """Konuşma aralıklarına karakter oranıyla kelime zamanları dağıt."""
    speech = []; t = 0.0
    for a, b in sil:
        if a > t + 0.02: speech.append((t, a))
        t = max(t, b)
    if dur > t + 0.05: speech.append((t, dur))
    total = sum(b - a for a, b in speech)
    words = text.split()
    # ağırlık: harf sayısı + noktalama sonrası küçük ek
    wts = [len(re.sub(r"[^\wçğıöşüÇĞİÖŞÜâ]", "", w)) + 1.5 for w in words]
    S = sum(wts); out = []; acc = 0
    def at(frac):
        x = frac * total
        for a, b in speech:
            if x <= b - a: return a + x
            x -= b - a
        return speech[-1][1]
    for w, wt in zip(words, wts):
        s = at(acc / S); acc += wt; e = at(acc / S)
        out.append((w, s + lead, e + lead))
    return out

def sentences(words):
    """Cümle başlangıçlarını (kelime indeksi) döndür."""
    idx = [0]
    for i, (w, s, e) in enumerate(words[:-1]):
        if re.search(r"[.?!]$", w): idx.append(i + 1)
    return idx

class Captions:
    def __init__(self, words, y=1470, size=64, font="poppins", hl=(255, 214, 10), fg=(255, 255, 255), maxw=4):
        self.words = words; self.y = y; self.size = size; self.font = font; self.hl = hl; self.fg = fg
        # gruplar: en fazla maxw kelime, noktalama ile böl
        g = []; cur = []
        for i, (w, s, e) in enumerate(words):
            cur.append(i)
            if len(cur) >= maxw or re.search(r"[.,?!:]$", w): g.append(cur); cur = []
        if cur: g.append(cur)
        self.groups = g
    def draw(self, d, t, alpha=1.0):
        for gi, grp in enumerate(self.groups):
            s0 = self.words[grp[0]][1]; e1 = self.words[grp[-1]][2]
            nxt = self.words[self.groups[gi + 1][0]][1] if gi + 1 < len(self.groups) else e1 + 1.2
            if s0 - 0.05 <= t < nxt:
                fnt = F(self.size, self.font)
                txt = [self.words[i][0] for i in grp]
                widths = [d.textlength(w + " ", font=fnt) for w in txt]
                tw = sum(widths)
                if tw > W - 90:
                    fnt = F(self.size * (W - 90) / tw, self.font); widths = [d.textlength(w + " ", font=fnt) for w in txt]; tw = sum(widths)
                x = (W - tw) / 2
                pop = ease((t - s0) / 0.12)
                for i, w, wd in zip(grp, txt, widths):
                    act = self.words[i][1] - 0.03 <= t < self.words[i][2] + 0.03
                    col = self.hl if act else self.fg
                    dy = -6 if act else 0
                    d.text((x, self.y + dy + 20 * (1 - pop)), w, font=fnt, fill=col, stroke_width=7, stroke_fill=(10, 10, 14))
                    x += wd
                return

class Writer:
    def __init__(self, path, crf="10"):
        self.path = path
        self.p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                                   "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "slow", "-tune", "animation", "-crf", crf, "-x264-params", "aq-mode=3",
                                   "-pix_fmt", "yuv420p", path + ".v.mp4"], stdin=subprocess.PIPE)
    def add(self, img): self.p.stdin.write(img.tobytes())
    def finish(self, audio):
        self.p.stdin.close(); assert self.p.wait() == 0
        a = np.tanh(audio) * 0.8
        with wave.open(self.path + ".wav", "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", self.path + ".v.mp4", "-i", self.path + ".wav", "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-c:a", "aac", "-shortest", self.path + ".m.mp4"], check=True)
        os.remove(self.path + ".v.mp4"); os.remove(self.path + ".wav"); os.rename(self.path + ".m.mp4", self.path)

class Audio:
    def __init__(self, dur): self.a = np.zeros(int(SR * (dur + 2)))
    def put(self, t, tone):
        i0 = int(t * SR)
        if 0 <= i0 < len(self.a): seg = self.a[i0:i0 + len(tone)]; seg += tone[:len(seg)]
    def whoosh(self, t, vol=0.10):
        n = int(SR * 0.35); rng = np.random.default_rng(int(t * 997) + 1)
        x = rng.uniform(-1, 1, n); env = np.sin(np.linspace(0, np.pi, n)) ** 2
        x = np.convolve(x, np.ones(30) / 30, mode="same"); self.put(t - 0.15, x * env * vol * 3)
    def pop(self, t, f=880, vol=0.08):
        tt = np.arange(int(SR * 0.12)) / SR; self.put(t, np.sin(2 * np.pi * f * tt) * np.exp(-tt * 35) * vol)
    def pad(self, dur, base=110, vol=0.025):
        tt = np.arange(int(SR * dur)) / SR
        x = sum(np.sin(2 * np.pi * base * m * tt) for m in (1, 1.5, 2, 3)) / 4
        lfo = 0.6 + 0.4 * np.sin(2 * np.pi * 0.1 * tt)
        fade = np.minimum(1, np.minimum(tt / 1.5, (dur - tt) / 1.5))
        self.put(0, x * lfo * fade * vol)

def render(out, text, segname, scenes, bg_fn, dur_pad=1.6, cap_kw=None, overlay_fn=None, pad_base=110):
    """scenes: cümle sayısı kadar draw fonksiyonu: fn(img, d, ts, sd, t). bg_fn(t) -> Image"""
    dur, sil = load_segs("/home/claude/nar/segs.txt", segname)
    WJ = json.load(open("/home/claude/nar/words.json")) if os.path.exists("/home/claude/nar/words.json") else {}
    key = segname[2:]
    if key in WJ: words = [(w, s + 0.15, e + 0.15) for w, s, e in WJ[key]]
    else: words = word_times(text, dur, sil, lead=0.15)
    st = sentences(words)
    starts = [words[i][1] for i in st]
    assert len(starts) == len(scenes), (segname, len(starts), len(scenes))
    total = dur + 0.15 + dur_pad
    ends = starts[1:] + [total]
    cap = Captions(words, **(cap_kw or {}))
    wr = Writer(out); au = Audio(total); au.pad(total, pad_base)
    for s in starts: au.whoosh(s)
    for fr in range(int(total * FPS)):
        t = fr / FPS
        i = max(q for q in range(len(starts)) if starts[q] <= t) if t >= starts[0] else 0
        img = bg_fn(t); d = ImageDraw.Draw(img)
        r = scenes[i](img, d, t - starts[i], ends[i] - starts[i], t)
        if r is not None: img = r; d = ImageDraw.Draw(img)
        if overlay_fn: overlay_fn(img, d, t)
        cap.draw(d, t)
        wr.add(img)
    wr.finish(au.a)
    return dict(words=words, starts=starts, total=total)

# ---------- 2x süper örnekleme (kenar yumuşatma) ----------
SS = 2
_orig_new = Image.new
def _new(mode, size, *a, **k):
    if tuple(size) == (W, H): size = (W * SS, H * SS)
    return _orig_new(mode, size, *a, **k)
Image.new = _new
_orig_draw = ImageDraw.Draw
_fcache = {}
def _sf(font, s):
    key = (font.path, font.size * s)
    if key not in _fcache: _fcache[key] = ImageFont.truetype(font.path, int(font.size * s))
    return _fcache[key]
def _sc(v, s):
    if isinstance(v, (int, float)): return v * s
    if isinstance(v, (list, tuple)): return type(v)(_sc(x, s) for x in v) if not isinstance(v, tuple) else tuple(_sc(x, s) for x in v)
    return v
class SSDraw:
    def __init__(self, img):
        self.d = _orig_draw(img); self.s = img.width / W
    def _k(self, k):
        s = self.s
        for key in ("width", "radius", "stroke_width"):
            if key in k and k[key]: k[key] = int(round(k[key] * s))
        if "font" in k and k["font"] is not None: k["font"] = _sf(k["font"], s)
        return k
    def text(self, xy, txt, **k): return self.d.text(_sc(xy, self.s), txt, **self._k(k))
    def textlength(self, txt, font=None, **k): return self.d.textlength(txt, font=_sf(font, self.s)) / self.s
    def line(self, xy, **k): return self.d.line(_sc(list(xy), self.s), **self._k(k))
    def polygon(self, xy, **k): return self.d.polygon(_sc(list(xy), self.s), **self._k(k))
    def ellipse(self, xy, **k): return self.d.ellipse(_sc(xy, self.s), **self._k(k))
    def rectangle(self, xy, **k): return self.d.rectangle(_sc(xy, self.s), **self._k(k))
    def rounded_rectangle(self, xy, **k): return self.d.rounded_rectangle(_sc(xy, self.s), **self._k(k))
    def arc(self, xy, start, end, **k): return self.d.arc(_sc(xy, self.s), start, end, **self._k(k))
    def point(self, xy, **k):
        x, y = xy; s = self.s; return self.d.rectangle((x * s, y * s, x * s + s - 1, y * s + s - 1), **k)
import sys as _sys
def _draw(img, *a, **k):
    caller = _sys._getframe(1).f_globals.get("__name__", "")
    if img.width == W * SS and not caller.startswith("PIL"): return SSDraw(img)
    return _orig_draw(img, *a, **k)
ImageDraw.Draw = _draw
_orig_add = Writer.add
def _add(self, img):
    if img.width != W: img = img.resize((W, H), Image.LANCZOS)
    _orig_add(self, img)
Writer.add = _add
_orig_blur = ImageFilter.GaussianBlur
