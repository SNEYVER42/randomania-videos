"""Zaman çizelgesi stili: krem zemin, dikey çizgi, açılan olay kartları."""
import sys, json; sys.path.insert(0, "/home/claude/nar")
from engine import *
TEXT = json.load(open("/home/claude/nar/texts.json"))["kahve"]
BG = (246, 238, 226); INK = (40, 28, 22); BROWN = (120, 70, 40); ORG = (214, 110, 40); CREAM = (255, 250, 242)
EV = [("?", "İlk kahvehane", "ne zaman açıldı?"), ("YEMEN", "Hikâye", "burada başlıyor"), ("1500'ler", "Kahve", "Osmanlı sarayında"),
      ("1554", "Tahtakale", "Hakem ve Şems"), ("1600'ler", "Kahvehaneler", "şehrin buluşma yeri"), ("2013", "UNESCO", "Somut olmayan kültürel miras"), ("☕", "Sade mi,", "şekerli mi?")]
base = Image.new("RGB", (W, H), BG); bd = ImageDraw.Draw(base)
for i in range(400):
    x, y = random.Random(i).uniform(0, W), random.Random(i * 7).uniform(0, H); bd.point((x, y), fill=(230, 220, 205))
def bgf(t): return base.copy()
def cup(d, x, y, s, t, steam=True):
    d.rounded_rectangle((x - 70 * s, y - 50 * s, x + 70 * s, y + 60 * s), radius=int(30 * s), fill=CREAM, outline=INK, width=int(6 * s))
    d.ellipse((x - 60 * s, y - 62 * s, x + 60 * s, y - 38 * s), fill=(90, 50, 30), outline=INK, width=int(5 * s))
    d.arc((x + 50 * s, y - 25 * s, x + 110 * s, y + 35 * s), -90, 90, fill=INK, width=int(7 * s))
    d.ellipse((x - 110 * s, y + 52 * s, x + 110 * s, y + 82 * s), fill=CREAM, outline=INK, width=int(5 * s))
    if steam:
        for q in range(3):
            xx = x - 30 * s + q * 30 * s
            d.line([(xx + 10 * s * math.sin(t * 3 + v * .7 + q), y - 80 * s - v * 18 * s) for v in range(7)], fill=(170, 150, 130), width=int(6 * s), joint="curve")
def make_scene(i):
    def sc(img, d, ts, sd, t):
        LX = 170; y0 = 330; gap = 150
        top = max(0, i - 3)
        d.line((LX, 300, LX, 1380), fill=(200, 185, 165), width=10)
        prog = (i + ease(ts / .6)) / len(EV)
        d.line((LX, 300, LX, 300 + 1080 * min(1, prog * 1.15)), fill=ORG, width=10)
        for j in range(top, i + 1):
            yy = y0 + (j - top) * gap * 2.2
            k = ease(ts / .5) if j == i else 1
            yr, a, b = EV[j]
            act = j == i
            d.ellipse((LX - 26, yy - 26, LX + 26, yy + 26), fill=ORG if act else BROWN, outline=CREAM, width=6)
            x0 = LX + 70 + 60 * (1 - k)
            d.rounded_rectangle((x0, yy - 120, W - 60, yy + 150), radius=26, fill=CREAM if act else (238, 228, 214), outline=ORG if act else (210, 195, 175), width=5)
            d.text((x0 + 40, yy - 95), yr, font=F(84 if act else 60, "archivo"), fill=ORG if act else BROWN)
            d.text((x0 + 40, yy + 10), a, font=F(52), fill=INK); d.text((x0 + 40, yy + 72), b, font=F(40, "dejavur"), fill=scale(INK, 1.6))
        if i in (0, 6): cup(d, W - 220, 1180, 1.2, t)
        d.text((60, 120), "Türk kahvesinin yolculuğu", font=F(50, "archivo"), fill=INK)
        d.text((60, 190), "randomania", font=F(32), fill=BROWN)
    return sc
def ov(img, d, t): d.text((W - 60, 1850), "Kaynak: Peçevi Tarihi; UNESCO (2013)", font=F(22), fill=(150, 130, 110), anchor="ra")
if __name__ == "__main__":
    render(sys.argv[1], TEXT, "n_kahve", [make_scene(i) for i in range(7)], bgf, overlay_fn=ov, pad_base=131,
           cap_kw=dict(y=1500, fg=(255, 255, 255), hl=(255, 196, 60)))
