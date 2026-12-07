"""Hareketli tipografi: siyah zemin, dev kelimeler, harf harf açılan 70 harf."""
import sys, json; sys.path.insert(0, "/home/claude/nar")
from engine import *
TEXT = json.load(open("/home/claude/nar/texts.json"))["kelime"]
LONG = "Muvaffakiyetsizleştiricileştiriveremeyebileceklerimizdenmişsinizcesine"
BG = (12, 10, 10); WHT = (245, 240, 232); ORG = (255, 120, 40); GLD = (255, 205, 90)
def bgf(t):
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    g = Image.new("RGB", (W, H)); gd = ImageDraw.Draw(g); x = W * .8 + 60 * math.sin(t * .4); gd.ellipse((x - 260, 60, x + 260, 580), fill=(150, 60, 10))
    return ImageChops.add(img, g.filter(ImageFilter.GaussianBlur(120)))
def big(d, lines, ts, size=170, font="anton", y0=420, col=WHT, accent=None):
    for i, ln in enumerate(lines):
        k = ease((ts - i * .18) / .35)
        if k <= 0: continue
        c = ORG if accent == i else col
        d.text((70, y0 + i * size * 1.02 + 40 * (1 - k)), ln, font=F(size, font), fill=c)
def chunks(s, n): return [s[i:i + n] for i in range(0, len(s), n)]
def s0(img, d, ts, sd, t): big(d, ["EN UZUN", "TÜRKÇE", "KELİMEYİ", "OKU!"], ts, accent=3)
def s1(img, d, ts, sd, t):
    n = int(len(LONG) * min(1, ts / (sd * .9)))
    rows = chunks(LONG, 10)
    for i, r in enumerate(rows):
        vis = max(0, min(len(r), n - i * 10))
        d.text((70, 300 + i * 150), r[:vis], font=F(118, "mono"), fill=GLD if i % 2 else WHT)
    d.text((W - 70, 1380), f"{n}/70", font=F(60, "archivo"), fill=ORG, anchor="ra")
def s2(img, d, ts, sd, t):
    k = ease(ts / .6); d.text((W / 2, 500), str(int(70 * k)), font=F(520, "anton"), fill=ORG, anchor="ma"); d.text((W / 2, 1150), "HARF", font=F(150, "anton"), fill=WHT, anchor="ma")
def s3(img, d, ts, sd, t):
    d.text((70, 360), "KÖK:", font=F(90, "archivo"), fill=scale(WHT, .6))
    d.text((70, 480), "MUVAFFAKİYET", font=F(140, "anton"), fill=GLD); k = ease((ts - .8) / .4)
    if k > 0: d.text((70, 700), "= BAŞARI", font=F(140, "anton"), fill=ORG)
def s4(img, d, ts, sd, t):
    d.text((70, 330), "muvaffakiyet", font=F(76, "mono"), fill=GLD)
    rest = LONG[12:]; rows = chunks(rest, 13); n = int(len(rest) * min(1, ts / (sd * .8)))
    for i, r in enumerate(rows):
        vis = max(0, min(len(r), n - i * 13)); d.text((70, 450 + i * 110), r[:vis], font=F(76, "mono"), fill=ORG)
    d.text((70, 1300), "geri kalan her şey: EK", font=F(60, "archivo"), fill=WHT)
def s5(img, d, ts, sd, t):
    parts = ["göz", "+lük", "+çü", "+lük", "+ler", "+imiz"]; n = min(len(parts), int(ts * 3) + 1)
    d.text((70, 360), "EKLEMELİ DİL", font=F(110, "anton"), fill=GLD)
    x = 70; y = 620
    for p in parts[:n]:
        f = F(96, "archivo"); w = d.textlength(p, font=f)
        if x + w > W - 60: x = 70; y += 130
        d.text((x, y), p, font=f, fill=ORG if p.startswith("+") else WHT); x += w + 8
def s6(img, d, ts, sd, t): big(d, ["TEK", "NEFESTE", "OKUYABİLDİN", "Mİ?"], ts, size=160, accent=3)
def ov(img, d, t): d.text((70, 90), "randomania", font=F(34), fill=(150, 130, 120)); d.text((W - 60, 1850), "Not: Resmî sözlükte yer almayan, eklerle türetilmiş örnek kelime", font=F(22), fill=(130, 115, 105), anchor="ra")
if __name__ == "__main__":
    render(sys.argv[1], TEXT, "n_kelime", [s0, s1, s2, s3, s4, s5, s6], bgf, overlay_fn=ov, pad_base=82,
           cap_kw=dict(y=1560, size=56, maxw=3, hl=(255, 150, 60)))
