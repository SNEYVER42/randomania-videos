"""Grafik animasyonu: büyüyen çubuk grafik, sayaçlar."""
import sys, json; sys.path.insert(0, "/home/claude/nar")
from engine import *
TEXT = json.load(open("/home/claude/nar/texts.json"))["cay"]
BG = (250, 247, 240); INK = (30, 32, 40); RED = (210, 50, 40); MUTED = (180, 175, 165)
DATA = [("İngiltere", 1.94, (90, 120, 200)), ("İrlanda", 2.19, (70, 170, 110)), ("Türkiye", 3.16, RED)]
base = Image.new("RGB", (W, H), BG); bd = ImageDraw.Draw(base)
for y in range(560, 1300, 120): bd.line((120, y, W - 80, y), fill=(232, 228, 218), width=2)
def bgf(t): return base.copy()
def chart(d, shown, ts, focus=None, xs=None):
    x0 = 150; bw = 200; gap = 90; y0 = 1300; scl = 220
    d.line((120, y0, W - 80, y0), fill=INK, width=4)
    for i, (n, v, c) in enumerate(DATA):
        if i >= shown: continue
        k = ease(ts / .8) if i == shown - 1 else 1
        h = v * scl * k; x = x0 + i * (bw + gap)
        col = c if focus in (None, i) else mix(c, BG, .6)
        d.rounded_rectangle((x, y0 - h, x + bw, y0), radius=14, fill=col)
        d.text((x + bw / 2, y0 - h - 70), f"{v * k:.2f}".replace(".", ","), font=F(56, "archivo"), fill=INK, anchor="ma")
        d.text((x + bw / 2, y0 + 20), n, font=F(42), fill=INK, anchor="ma")
    d.text((120, 1390), "kg çay / kişi / yıl", font=F(34, "dejavur"), fill=scale(INK, 2))
def title(d, a, b=None, col=RED):
    d.text((60, 160), a, font=F(70, "archivo"), fill=INK)
    if b: d.text((60, 255), b, font=F(70, "archivo"), fill=col)
def glass(d, x, y, s, fillk):
    pts = [(x - 40 * s, y - 90 * s), (x - 26 * s, y - 30 * s), (x - 34 * s, y + 40 * s), (x + 34 * s, y + 40 * s), (x + 26 * s, y - 30 * s), (x + 40 * s, y - 90 * s)]
    top = y + 40 * s - 120 * s * fillk
    d.polygon([(x - 34 * s, y + 40 * s), (x + 34 * s, y + 40 * s), (x + 30 * s, top), (x - 30 * s, top)], fill=(190, 60, 20))
    d.line(pts, fill=INK, width=int(6 * s)); d.line((x - 60 * s, y + 52 * s, x + 60 * s, y + 52 * s), fill=INK, width=int(6 * s))
def s0(img, d, ts, sd, t):
    title(d, "Kişi başı en çok", "çay içen ülke?")
    for q in range(3): glass(d, 330 + q * 210, 900, 1.6, min(1, max(0, ts * 1.2 - q * .3)))
def s1(img, d, ts, sd, t):
    title(d, "Çin değil.", "Hindistan da değil.")
    for q, n in enumerate(("ÇİN", "HİNDİSTAN")):
        k = ease((ts - q * .5) / .4); y = 700 + q * 260
        d.text((W / 2, y), n, font=F(110, "anton"), fill=MUTED, anchor="ma")
        if k > 0: d.line((W / 2 - 300, y + 75, W / 2 - 300 + 600 * k, y + 75), fill=RED, width=16)
def s2(img, d, ts, sd, t): chart(d, 1, ts); title(d, "3. İngiltere")
def s3(img, d, ts, sd, t): chart(d, 2, ts); title(d, "2. İrlanda")
def s4(img, d, ts, sd, t): chart(d, 2, 1); title(d, "Ve birinci...")
def s5(img, d, ts, sd, t): chart(d, 3, ts, focus=2); title(d, "1. TÜRKİYE!")
def s6(img, d, ts, sd, t): chart(d, 3, 1, focus=2); title(d, "3 kg'dan fazla", "kişi başı / yıl")
def s7(img, d, ts, sd, t):
    chart(d, 3, 1, focus=2); k = ease(ts / .5)
    d.rounded_rectangle((560, 380, 1000, 520), radius=20, fill=RED); d.text((780, 450), f"≈ {1.44 * k:.1f}x".replace(".", ","), font=F(80, "archivo"), fill=(255, 255, 255), anchor="mm")
    title(d, "En yakın rakibin", "~1,5 katı")
def s8(img, d, ts, sd, t):
    title(d, "Sen bugün", "kaçıncı bardaktasın?")
    n = min(6, int(ts * 3) + 1)
    for q in range(n): glass(d, 190 + (q % 3) * 350, 820 + (q // 3) * 330, 1.4, 1)
def ov(img, d, t): d.text((60, 80), "randomania", font=F(34), fill=(160, 150, 140)); d.text((W - 60, 1850), "Kaynak: Statista (2020), kişi başı yıllık çay tüketimi", font=F(22), fill=(160, 150, 140), anchor="ra")
if __name__ == "__main__":
    render(sys.argv[1], TEXT, "n_cay", [s0, s1, s2, s3, s4, s5, s6, s7, s8], bgf, overlay_fn=ov, pad_base=110, cap_kw=dict(y=1520))
