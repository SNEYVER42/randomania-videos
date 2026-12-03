"""3D ayrıştırma (patlatılmış görünüm): kalemin parçaları ayrılır, etiketlenir."""
import sys, json; sys.path.insert(0, "/home/claude/nar")
from engine import *
TEXT = json.load(open("/home/claude/nar/texts.json"))["kalem"]
BG = (238, 234, 228); INK = (40, 40, 46); ORG = (232, 120, 40); WOOD = (226, 178, 120); YEL = (246, 196, 40); GR = (60, 62, 70)
base = Image.new("RGB", (W, H), BG); bd = ImageDraw.Draw(base)
for r in range(700, 0, -20): c = int(238 + 12 * (1 - r / 700)); bd.ellipse((W / 2 - r, 880 - r, W / 2 + r, 880 + r), fill=(c, c - 3, c - 8))
def bgf(t): return base.copy()
CX = W / 2
def part_lead(d, y, k, hl=False, mix_k=None):
    w = 22; L = 620; d.rounded_rectangle((CX - w, y - L / 2, CX + w, y + L / 2), radius=20, fill=(30, 30, 34) if not hl else (50, 50, 58), outline=ORG if hl else INK, width=4)
    if mix_k is not None:
        for q in range(40):
            rr = random.Random(q); yy = y - L / 2 + rr.uniform(0, L); xx = CX + rr.uniform(-w + 4, w - 4)
            col = (120, 120, 130) if q / 40 < mix_k else (190, 150, 110)
            d.ellipse((xx - 4, yy - 4, xx + 4, yy + 4), fill=col)
def part_wood(d, y, half, off):
    # iki yarım ahşap gövde, yanlara açılır
    for s in (-1, 1):
        x = CX + s * off
        d.polygon([(x - 70, y - 320), (x + 70, y - 320), (x + 70, y + 320), (x - 70, y + 320)], fill=YEL if half else WOOD, outline=INK)
        d.rectangle((x - 70, y - 320, x + 70, y + 320), outline=INK, width=5)
        d.line((x + s * -40, y - 320, x + s * -40, y + 320), fill=scale(WOOD, .85), width=3)
def tip(d, y, off):
    d.polygon([(CX - 70, y + 320 + off), (CX + 70, y + 320 + off), (CX, y + 460 + off)], fill=WOOD, outline=INK)
    d.polygon([(CX - 18, y + 418 + off), (CX + 18, y + 418 + off), (CX, y + 460 + off)], fill=(30, 30, 34))
def eraser(d, y, off):
    d.rectangle((CX - 70, y - 380 - off, CX + 70, y - 330 - off), fill=(190, 190, 196), outline=INK, width=5)
    d.rounded_rectangle((CX - 66, y - 460 - off, CX + 66, y - 380 - off), radius=14, fill=(240, 130, 150), outline=INK, width=5)
def label(d, x, y, tx, k, side=1):
    if k <= 0: return
    x2 = x + side * 170 * ease(k); d.line((x, y, x2, y), fill=ORG, width=5); d.ellipse((x - 8, y - 8, x + 8, y + 8), fill=ORG)
    d.text((x2 + side * 14, y), tx, font=F(42), fill=INK, anchor="lm" if side > 0 else "rm")
def pencil(d, ex, ts, labels=()):
    y = 880; off = 160 * ex
    part_wood(d, y, False, off); part_lead(d, y, 1, hl=ex > .5); tip(d, y, off * .6); eraser(d, y, off * .6)
    for (tx, yy, side, k) in labels: label(d, CX + side * (off + 80) if "Ahşap" in tx else CX + side * 30, yy, tx, k, side)
def title(d, a, b=None, col=ORG):
    d.text((60, 140), a, font=F(76, "archivo"), fill=INK)
    if b: d.text((60, 240), b, font=F(76, "archivo"), fill=col)
def s0(img, d, ts, sd, t): pencil(d, 0, ts); title(d, "Kurşun kalemde", "hiç kurşun yok!")
def s1(img, d, ts, sd, t): pencil(d, ease(ts / sd), ts); title(d, "Peki", "ne var?")
def s2(img, d, ts, sd, t): pencil(d, 1, ts, [("Ahşap gövde", 700, -1, ts / .4)]); title(d, "1. Ahşap gövde")
def s3(img, d, ts, sd, t): pencil(d, 1, ts, [("Ahşap gövde", 700, -1, 1), ("Siyah çubuk", 1000, 1, ts / .4)]); title(d, "2. İnce siyah çubuk")
def s4(img, d, ts, sd, t):
    pencil(d, 1, ts); part_lead(d, 880, 1, True, mix_k=.7)
    for q, (tx, c) in enumerate((("GRAFİT", (90, 90, 100)), ("KİL", (190, 150, 110)))):
        k = ease((ts - q * .4) / .4); x = 200 + q * 680
        d.ellipse((x - 110 * k, 1250 - 110 * k, x + 110 * k, 1250 + 110 * k), fill=c, outline=INK, width=5)
        if k > .5: d.text((x, 1250), tx, font=F(40, "archivo"), fill=(255, 255, 255), anchor="mm")
    title(d, "Grafit + Kil")
def bar(d, ts, gk):
    for q, (tx, v) in enumerate((("Grafit", gk), ("Kil", 1 - gk))):
        y = 1180 + q * 110; d.text((80, y), tx, font=F(44), fill=INK)
        d.rounded_rectangle((280, y + 6, 280 + 680 * v * ease(ts / .6), y + 60), radius=12, fill=(60, 60, 70) if q == 0 else (190, 150, 110))
def stroke(d, ts, dark):
    c = int(lerp(200, 25, dark)); pts = [(140 + q * 20, 520 + 40 * math.sin(q * .5)) for q in range(int(40 * min(1, ts / 1.2)))]
    if len(pts) > 1: d.line(pts, fill=(c, c, c), width=18, joint="curve")
def s5(img, d, ts, sd, t): pencil(d, .3, ts); stroke(d, ts, 1); bar(d, ts, .8); title(d, "Çok grafit", "= koyu yazı")
def s6(img, d, ts, sd, t): pencil(d, .3, ts); stroke(d, ts, .3); bar(d, ts, .4); title(d, "Çok kil", "= sert uç")
def s7(img, d, ts, sd, t):
    pencil(d, .2, ts); k = ease(ts / .5)
    d.rounded_rectangle((120, 1150, W - 120, 1360), radius=26, fill=(255, 255, 255), outline=ORG, width=6)
    d.text((W / 2, 1185), "1795", font=F(90, "archivo"), fill=ORG, anchor="ma"); d.text((W / 2, 1295), "Nicolas-Jacques Conté", font=F(44), fill=INK, anchor="ma")
    title(d, "Mucit:", "Conté (Fransa)")
def s8(img, d, ts, sd, t): pencil(d, 1 - ease(ts / sd), ts); title(d, "Adı kurşun,", "içi GRAFİT")
def s9(img, d, ts, sd, t): pencil(d, 0, ts); title(d, "Bunu", "biliyor muydun?")
def ov(img, d, t): d.text((60, 70), "randomania · 3D ayrıştırma", font=F(30), fill=(140, 130, 120)); d.text((W - 60, 1850), "Kaynak: Conté patenti (1795), TÜBİTAK Bilim Çocuk", font=F(22), fill=(150, 140, 130), anchor="ra")
if __name__ == "__main__":
    render(sys.argv[1], TEXT, "n_kalem", [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9], bgf, overlay_fn=ov, pad_base=123, cap_kw=dict(y=1500))
