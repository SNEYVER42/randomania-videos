"""Çubuk adam (hıçkırık), karalama (muz), teknik şema (fermuar), izometrik (petek)."""
import sys, json; sys.path.insert(0, "/home/claude/nar")
from engine import *
T = json.load(open("/home/claude/nar/texts.json"))

# ---------- ÇUBUK ADAM: hıçkırık ----------
INK = (30, 30, 34); ORG = (232, 110, 40)
def bg_white(t):
    img = Image.new("RGB", (W, H), (252, 252, 250)); d = ImageDraw.Draw(img)
    g = Image.new("RGB", (W, H)); gd = ImageDraw.Draw(g); gd.ellipse((700, 300, 1100, 700), fill=(60, 30, 0)); img = ImageChops.subtract(img, g.filter(ImageFilter.GaussianBlur(120)))
    d = ImageDraw.Draw(img); d.line((0, 1260, W, 1260), fill=INK, width=6)
    for x in range(40, W, 90): d.line((x, 1270, x - 30, 1300), fill=INK, width=4)
    return img
def stick(d, x, y, s=1.0, jump=0, arms=0, face="ok", lean=0):
    y -= jump
    d.ellipse((x - 60 * s, y - 60 * s, x + 60 * s, y + 60 * s), outline=INK, width=int(9 * s), fill=(255, 255, 255))
    if face == "ok":
        d.ellipse((x - 25 * s, y - 15 * s, x - 13 * s, y - 3 * s), fill=INK); d.ellipse((x + 13 * s, y - 15 * s, x + 25 * s, y - 3 * s), fill=INK)
        d.arc((x - 25 * s, y - 5 * s, x + 25 * s, y + 30 * s), 20, 160, fill=INK, width=int(6 * s))
    elif face == "hic":
        d.line((x - 28 * s, y - 15 * s, x - 10 * s, y - 5 * s), fill=INK, width=int(6 * s)); d.line((x + 10 * s, y - 5 * s, x + 28 * s, y - 15 * s), fill=INK, width=int(6 * s))
        d.ellipse((x - 12 * s, y + 10 * s, x + 12 * s, y + 34 * s), outline=INK, width=int(6 * s))
    elif face == "think":
        d.ellipse((x - 25 * s, y - 15 * s, x - 13 * s, y - 3 * s), fill=INK); d.ellipse((x + 13 * s, y - 15 * s, x + 25 * s, y - 3 * s), fill=INK)
        d.line((x - 15 * s, y + 20 * s, x + 20 * s, y + 14 * s), fill=INK, width=int(6 * s))
    by = y + 60 * s; hy = y + 280 * s
    d.line((x, by, x + lean, hy), fill=INK, width=int(9 * s))
    d.line((x + lean, hy, x - 60 * s, hy + 200 * s + jump), fill=INK, width=int(9 * s)); d.line((x + lean, hy, x + 60 * s, hy + 200 * s + jump), fill=INK, width=int(9 * s))
    ay = by + 70 * s
    d.line((x, ay, x - 110 * s, ay + 100 * s - arms), fill=INK, width=int(9 * s)); d.line((x, ay, x + 110 * s, ay + 100 * s - arms), fill=INK, width=int(9 * s))
    return by, hy
def card(d, x, y, txt, k=1, col=ORG):
    if k <= 0: return
    f = F(46); tw = d.textlength(txt, font=f)
    d.rounded_rectangle((x, y + 20 * (1 - k), x + tw + 60, y + 90 + 20 * (1 - k)), radius=18, fill=(255, 255, 255), outline=col, width=5)
    d.text((x + 30, y + 22 + 20 * (1 - k)), txt, font=f, fill=INK)
def ttl(d, a, b=None):
    d.text((60, 140), a, font=F(80, "archivo"), fill=INK)
    if b: d.text((60, 240), b, font=F(80, "archivo"), fill=ORG)
def diaphragm(d, x, by, ts, contract=False):
    yy = by + 150; k = abs(math.sin(ts * 6)) if contract else .3 + .2 * math.sin(ts * 2)
    d.arc((x - 110, yy - 30 - 40 * k, x + 110, yy + 30 + 40 * k), 180, 360, fill=ORG, width=12)
H0 = 560
def h0(img, d, ts, sd, t): stick(d, W / 2, H0, 1.2, jump=40 * max(0, math.sin(ts * 5)) ** 8, face="hic"); ttl(d, "Hıçkırık", "neden olur?")
def h1(img, d, ts, sd, t): by, hy = stick(d, W / 2, H0, 1.2); diaphragm(d, W / 2, by, ts); card(d, 620, 760, "DİYAFRAM", ts / .4); ttl(d, "Göğüs ile karın", "arasında bir kas")
def h2(img, d, ts, sd, t):
    by, hy = stick(d, W / 2, H0, 1.2, arms=20 * math.sin(ts * 2)); diaphragm(d, W / 2, by, ts)
    for q in range(3):
        ph = (ts * .8 + q / 3) % 1; d.ellipse((W / 2 - 160 - 30 * ph, 500 - 40 * ph, W / 2 - 130 - 30 * ph, 530 - 40 * ph), outline=(120, 170, 230), width=4)
    ttl(d, "Normalde düzenli", "nefes alırsın")
def h3(img, d, ts, sd, t):
    by, hy = stick(d, W / 2, H0, 1.2, face="think"); diaphragm(d, W / 2, by, ts, True)
    if int(ts * 4) % 2: d.text((W / 2 + 160, 760), "!", font=F(140, "archivo"), fill=ORG)
    ttl(d, "Ama bazen aniden", "istemsizce kasılır")
def h4(img, d, ts, sd, t):
    by, hy = stick(d, W / 2, H0, 1.2); diaphragm(d, W / 2, by, ts, True)
    for q in range(6):
        ph = (ts * 2 + q / 6) % 1; x = W / 2 - 400 + 380 * ph; d.line((x, 520 + q * 8, x + 60, 520 + q * 8), fill=(110, 160, 230), width=8)
    ttl(d, "Hava hızla", "içeri dolar")
def h5(img, d, ts, sd, t):
    jump = 70 if .6 < ts < .9 else 0
    by, hy = stick(d, W / 2, H0, 1.2, jump=jump, face="hic")
    if ts > .6: d.text((W / 2 + 140, 380 - jump), "HIK!", font=F(170, "anton"), fill=ORG)
    d.rectangle((W / 2 - 25, by - 10 - jump, W / 2 + 25, by + 4 - jump), fill=ORG)
    ttl(d, "Ses telleri", "aniden kapanır")
def h6(img, d, ts, sd, t):
    stick(d, W / 2, H0, 1.2, face="hic")
    for q, tx in enumerate(("Hızlı yemek", "Gazlı içecek", "Heyecan")): card(d, 80 + (q % 2) * 480, 1000 + (q // 2) * 120, tx, (ts - q * .4) / .4)
    ttl(d, "Tetikleyiciler")
def h7(img, d, ts, sd, t): stick(d, W / 2, H0, 1.2, face="think", arms=80); d.text((W / 2 + 150, 420), "?", font=F(200, "anton"), fill=ORG); ttl(d, "Senin yöntemin", "ne?")

# ---------- KARALAMA: muz ----------
PAPER = (250, 248, 240); BLUE = (40, 70, 160); PEN = (30, 40, 80); YLW = (250, 210, 60); RD = (220, 60, 60); GRN = (70, 160, 80)
def bg_grid(t):
    img = Image.new("RGB", (W, H), (205, 160, 110)); d = ImageDraw.Draw(img)
    d.rectangle((50, 60, W - 50, H - 60), fill=PAPER)
    for x in range(50, W - 50, 44): d.line((x, 60, x, H - 60), fill=(220, 228, 240), width=2)
    for y in range(60, H - 60, 44): d.line((50, y, W - 50, y), fill=(220, 228, 240), width=2)
    for y in range(160, H - 100, 180): d.ellipse((70, y, 92, y + 22), fill=(205, 160, 110))
    return img
class Jit:
    def __init__(s, d, fr): s.d = d; s.r = random.Random(fr // 3)
    def j(s, p, a=2.2): return (p[0] + s.r.uniform(-a, a), p[1] + s.r.uniform(-a, a))
    def line(s, pts, col=PEN, w=7, prog=1.0):
        n = max(2, int(len(pts) * prog + .999)); s.d.line([s.j(p) for p in pts[:n]], fill=col, width=w, joint="curve")
    def poly(s, pts, fill, col=PEN, w=7): s.d.polygon([s.j(p) for p in pts], fill=fill); s.line(pts + [pts[0]], col, w)
def banana_tree(J, x, y, k):
    J.poly([(x - 40, y), (x + 40, y), (x + 30, y - 500 * k), (x - 30, y - 500 * k)], (150, 190, 90))
    for q in range(5): J.line([(x - 36, y - q * 100 * k - 30), (x + 36, y - q * 100 * k - 60)], (90, 130, 60), 5)
    if k > .9:
        for s in (-1, 1):
            J.poly([(x, y - 500), (x + s * 300, y - 620), (x + s * 360, y - 560), (x + s * 120, y - 470)], (110, 180, 80))
def banana(J, x, y, s=1.0):
    pts = [(x + s * 160 * math.cos(a), y + s * 60 * math.sin(a) + s * 40) for a in [math.pi * q / 14 for q in range(15)]]
    pts2 = [(x + s * 140 * math.cos(a), y + s * 20 * math.sin(a) + s * 30) for a in [math.pi * (14 - q) / 14 for q in range(15)]]
    J.poly(pts + pts2, YLW)
def strawberry(J, x, y, s=1.0, dots=True):
    pts = [(x - 120 * s, y - 60 * s), (x + 120 * s, y - 60 * s), (x + 90 * s, y + 60 * s), (x, y + 170 * s), (x - 90 * s, y + 60 * s)]
    J.poly(pts, RD)
    J.poly([(x - 80 * s, y - 60 * s), (x, y - 110 * s), (x + 80 * s, y - 60 * s), (x, y - 40 * s)], GRN)
    if dots:
        for q in range(14):
            rr = random.Random(q); px = x + rr.uniform(-80, 80) * s; py = y + rr.uniform(-30, 110) * s
            J.d.ellipse((px - 7, py - 10, px + 7, py + 10), fill=(250, 220, 90))
def hand_title(d, a, b=None):
    d.text((130, 150), a, font=F(74, "comic"), fill=BLUE)
    if b: d.text((130, 245), b, font=F(74, "comic"), fill=RD)
def star(J, x, y, r):
    pts = [(x + (r if q % 2 == 0 else r * .45) * math.cos(-math.pi / 2 + q * math.pi / 5), y + (r if q % 2 == 0 else r * .45) * math.sin(-math.pi / 2 + q * math.pi / 5)) for q in range(10)]
    J.line(pts + [pts[0]], BLUE, 5)
def m0(img, d, ts, sd, t): J = Jit(d, int(t * FPS)); banana_tree(J, W / 2, 1300, 1); hand_title(d, "Muz ağacı...", "ağaç değil!"); star(J, 900, 450, 40)
def m1(img, d, ts, sd, t):
    J = Jit(d, int(t * FPS)); banana_tree(J, W / 2, 1300, 1); hand_title(d, "O dev bir", "OT!")
    J.line([(W / 2 - 230 + 460 * q / 20, 1340 + 10 * math.sin(q)) for q in range(21)], RD, 10, prog=min(1, ts / .8))
def m2(img, d, ts, sd, t):
    J = Jit(d, int(t * FPS)); x = W / 2; y = 1300
    for q in range(4):
        r = 40 + q * 22; k = ease((ts - q * .25) / .3)
        if k > 0: J.line([(x + r * math.cos(a / 20 * 6.28), y - 450 + r * .4 * math.sin(a / 20 * 6.28)) for a in range(21)], GRN, 6)
    J.poly([(x - 120, y), (x + 120, y), (x + 120, y - 450), (x - 120, y - 450)], (170, 200, 110))
    hand_title(d, "Gövde = iç içe", "sarılmış yapraklar")
def m3(img, d, ts, sd, t): J = Jit(d, int(t * FPS)); banana(J, W / 2, 800, 2.2); hand_title(d, "Botanik olarak muz:", "üzümsü meyve"); star(J, 880, 1150, 50)
def m4(img, d, ts, sd, t):
    J = Jit(d, int(t * FPS)); banana(J, W / 2, 800, 2.2); hand_title(d, "Yani teknik olarak", "bir BERRY")
    d.text((W / 2, 1120), "berry ✓".replace(" ✓", ""), font=F(110, "comic"), fill=GRN, anchor="ma")
    J.line([(W / 2 + 230, 1180), (W / 2 + 270, 1220), (W / 2 + 350, 1120)], GRN, 12)
def m5(img, d, ts, sd, t): J = Jit(d, int(t * FPS)); strawberry(J, W / 2, 760, 2.4, False); hand_title(d, "Peki çilek?"); d.text((W / 2 + 280, 560), "?", font=F(200, "comic"), fill=BLUE)
def m6(img, d, ts, sd, t):
    J = Jit(d, int(t * FPS)); strawberry(J, W / 2, 760, 2.4, False); hand_title(d, "Çilek", "berry DEĞİL!")
    k = min(1, ts / .5); J.line([(W / 2 - 280, 500), (W / 2 - 280 + 560 * k, 500 + 600 * k)], RD, 16); J.line([(W / 2 + 280, 500), (W / 2 + 280 - 560 * k, 500 + 600 * k)], RD, 16)
def m7(img, d, ts, sd, t):
    J = Jit(d, int(t * FPS)); strawberry(J, W / 2 - 120, 780, 2.2)
    d.ellipse((W / 2 + 120, 640, W / 2 + 420, 940), outline=BLUE, width=8); d.ellipse((W / 2 + 230, 740, W / 2 + 310, 850), fill=(250, 220, 90), outline=PEN, width=5)
    J.line([(W / 2 + 20, 780), (W / 2 + 120, 790)], BLUE, 6)
    hand_title(d, "Her nokta", "ayrı bir meyve!")
def m8(img, d, ts, sd, t): J = Jit(d, int(t * FPS)); banana(J, 330, 820, 1.4); strawberry(J, 780, 760, 1.4); hand_title(d, "Bunu bilen", "var mıydı?")

# ---------- TEKNİK ŞEMA: fermuar ----------
BP = (18, 52, 112); BL = (220, 235, 255); BL2 = (120, 160, 220); ACC = (255, 190, 60)
def bg_bp(t):
    img = Image.new("RGB", (W, H), BP); d = ImageDraw.Draw(img)
    for x in range(0, W, 30): d.line((x, 0, x, H), fill=(26, 62, 126) if x % 150 else (36, 76, 146), width=1)
    for y in range(0, H, 30): d.line((0, y, W, y), fill=(26, 62, 126) if y % 150 else (36, 76, 146), width=1)
    d.rectangle((40, 40, W - 40, H - 40), outline=BL, width=3)
    d.rectangle((W - 420, H - 200, W - 40, H - 40), outline=BL, width=3); d.text((W - 400, H - 185), "RANDOMANIA", font=F(32, "mono"), fill=BL); d.text((W - 400, H - 140), "FERMUAR / ÇİZİM 01", font=F(26, "mono"), fill=BL2); d.text((W - 400, H - 100), "ÖLÇEK 10:1", font=F(26, "mono"), fill=BL2)
    return img
def tooth(d, x, y, side, hl=False):
    c = ACC if hl else BL
    d.rectangle((x - 30, y - 16, x + 30, y + 16), outline=c, width=4)
    d.ellipse((x - 12 + side * 26, y - 10, x + 12 + side * 26, y + 10), outline=c, width=4)
def zipper(d, zk, cx=W / 2, top=380, n=12, gap=70, hl=-1):
    # zk: 0 açık, 1 kapalı. üstten kapanır.
    for i in range(n):
        y = top + i * gap; closed = i / n < zk
        off = 34 if closed else 34 + 160 * min(1, (i / n - zk) * 3 + .2)
        tooth(d, cx - off, y, 1, hl == 0); tooth(d, cx + off, y + gap / 2, -1, hl == 0)
    sy = top + zk * n * gap
    d.polygon([(cx - 80, sy - 60), (cx + 80, sy - 60), (cx + 50, sy + 60), (cx - 50, sy + 60)], outline=ACC, width=5)
    return sy
def dim(d, x1, y1, x2, y2, txt):
    d.line((x1, y1, x2, y2), fill=BL2, width=2); d.text(((x1 + x2) / 2 + 10, (y1 + y2) / 2 - 30), txt, font=F(28, "mono"), fill=BL2)
def bt(d, a, b=None):
    d.text((80, 110), a, font=F(64, "mono"), fill=BL)
    if b: d.text((80, 190), b, font=F(64, "mono"), fill=ACC)
def f0(img, d, ts, sd, t): zipper(d, .5 + .3 * math.sin(ts * 1.5)); bt(d, "FERMUAR", "NASIL ÇALIŞIR?")
def f1(img, d, ts, sd, t): zipper(d, 0, hl=0); dim(d, 300, 380, 300, 1150, "2 SIRA DİŞ"); bt(d, "İKİ SIRA", "KÜÇÜK DİŞ")
def f2(img, d, ts, sd, t):
    x, y = W / 2, 760; s = 5
    d.rectangle((x - 30 * s, y - 16 * s, x + 30 * s, y + 16 * s), outline=BL, width=6)
    d.ellipse((x - 12 * s + 26 * s, y - 10 * s, x + 12 * s + 26 * s, y + 10 * s), outline=ACC, width=6)
    d.arc((x - 12 * s - 26 * s, y - 10 * s, x + 12 * s - 26 * s, y + 10 * s), 270, 90, fill=ACC, width=6)
    d.text((x + 140 * 1.8, y - 160), "ÇIKINTI", font=F(40, "mono"), fill=ACC); d.text((x - 380, y - 160), "OYUK", font=F(40, "mono"), fill=ACC)
    bt(d, "TEK DİŞ", "KESİT A-A")
def f3(img, d, ts, sd, t):
    zk = ease(ts / sd) * .6; sy = zipper(d, zk)
    d.line((W / 2 - 80, sy - 60, W / 2, sy + 40), fill=ACC, width=4); d.line((W / 2 + 80, sy - 60, W / 2, sy + 40), fill=ACC, width=4)
    d.text((W / 2 + 120, sy - 20), "Y KANAL", font=F(36, "mono"), fill=ACC); bt(d, "SÜRGÜ YUKARI", "→ SIRALAR BİRLEŞİR")
def f4(img, d, ts, sd, t): zipper(d, .6 + .4 * ease(ts / sd)); bt(d, "DİŞLER GEÇER", "VE KİLİTLENİR")
def f5(img, d, ts, sd, t):
    sy = zipper(d, 1 - .7 * ease(ts / sd)); d.polygon([(W / 2 - 14, sy + 70), (W / 2 + 14, sy + 70), (W / 2, sy + 10)], fill=ACC)
    d.text((W / 2 + 120, sy + 40), "KAMA", font=F(36, "mono"), fill=ACC); bt(d, "SÜRGÜ AŞAĞI", "→ KAMA AYIRIR")
def f6(img, d, ts, sd, t): zipper(d, .5 + .5 * math.sin(ts * 3)); bt(d, "BASİT AMA", "DÂHİCE!")
def f7(img, d, ts, sd, t): zipper(d, .5 + .5 * math.sin(ts * 2)); bt(d, "BUGÜN KAÇ", "FERMUAR AÇTIN?")

# ---------- İZOMETRİK: petek ----------
HBG = (24, 18, 10); HON = (245, 170, 30); WAX = (255, 214, 110); DARK = (160, 100, 20)
def bg_iso(t):
    img = Image.new("RGB", (W, H), HBG); g = Image.new("RGB", (W, H)); gd = ImageDraw.Draw(g)
    gd.ellipse((W / 2 - 500, 400, W / 2 + 500, 1300), fill=(90, 55, 10)); return ImageChops.add(img, g.filter(ImageFilter.GaussianBlur(150)))
def iso(x, y, z): return (W / 2 + (x - y) * math.cos(math.pi / 6), 900 + (x + y) * math.sin(math.pi / 6) - z)
def prism(d, cx, cy, r, h, top, side, sides=6, rot=0):
    pts = [(cx + r * math.cos(rot + q * 2 * math.pi / sides), cy + r * math.sin(rot + q * 2 * math.pi / sides)) for q in range(sides)]
    top3 = [iso(x, y, h) for x, y in pts]; bot3 = [iso(x, y, 0) for x, y in pts]
    for q in range(sides):
        a, b = q, (q + 1) % sides
        if (bot3[a][1] + bot3[b][1]) / 2 > iso(cx, cy, 0)[1] - 1:
            d.polygon([top3[a], top3[b], bot3[b], bot3[a]], fill=side, outline=DARK)
    d.polygon(top3, fill=top, outline=DARK)
def hexgrid(d, n, h, ts, fill_k=0, shape=6):
    r = 62; cells = []
    for i in range(-3, 4):
        for j in range(-3, 4):
            x = i * r * 1.5; y = j * r * math.sqrt(3) + (i % 2) * r * math.sqrt(3) / 2
            if x * x + y * y < (r * 4.2) ** 2: cells.append((x + y * .0, y))
    cells.sort(key=lambda c: c[0] + c[1])
    m = int(len(cells) * n)
    for q, (x, y) in enumerate(cells[:m]):
        top = mix(WAX, HON, fill_k if (q * 7) % 10 < fill_k * 10 else 0)
        if shape == 6: prism(d, x, y, r * .97, h, top, scale(WAX, .75))
        elif shape == 0: prism(d, x, y, r * .8, h, top, scale(WAX, .75), sides=24)
def pt(d, a, b=None):
    d.text((60, 150), a, font=F(78, "archivo"), fill=(255, 235, 200))
    if b: d.text((60, 250), b, font=F(78, "archivo"), fill=HON)
def shape_row(d, ts, hl):
    for q, (nm, sides) in enumerate((("Üçgen", 3), ("Kare", 4), ("Altıgen", 6))):
        x = 220 + q * 320; y = 1250; k = ease((ts - q * .3) / .3)
        if k <= 0: continue
        r = 90 * k; col = HON if q == hl else (200, 180, 150)
        rot = -math.pi / 2 if sides == 3 else math.pi / 4 if sides == 4 else 0
        d.polygon([(x + r * math.cos(rot + i * 2 * math.pi / sides), y + r * math.sin(rot + i * 2 * math.pi / sides)) for i in range(sides)], outline=col, width=8)
        d.text((x, y + 120), nm, font=F(40), fill=col, anchor="ma")
def p0(img, d, ts, sd, t): hexgrid(d, min(1, ts / 1.5), 60, ts); pt(d, "Arılar neden", "ALTIGEN yapar?")
def p1(img, d, ts, sd, t): hexgrid(d, 1, 60, ts); pt(d, "Boşluk bırakmadan", "en verimli şekil")
def p2(img, d, ts, sd, t):
    hexgrid(d, min(1, ts / 1.2), 60, ts, shape=0); pt(d, "Daire?", "Aralarda BOŞLUK")
    if ts > 1.2: d.text((W / 2, 1300), "✗".replace("✗", "X"), font=F(160, "anton"), fill=(230, 70, 60), anchor="ma")
def p3(img, d, ts, sd, t): hexgrid(d, 1, 40, ts); shape_row(d, ts, 2); pt(d, "Aynı alan,", "en kısa duvar")
def p4(img, d, ts, sd, t): hexgrid(d, 1, 60 + 30 * ease(ts / sd), ts, fill_k=ease(ts / sd)); pt(d, "Az bal mumu,", "ÇOK BAL")
def p5(img, d, ts, sd, t): hexgrid(d, 1, 90, ts, fill_k=1); pt(d, "Doğa en verimli", "yolu seçmiş")
def p6(img, d, ts, sd, t): hexgrid(d, 1, 90, ts, fill_k=1); pt(d, "Başka hangi canlı", "mühendis gibi?")

def ov_dark(img, d, t): d.text((60, 70), "randomania", font=F(32), fill=(190, 150, 90))
def ov_white(img, d, t): d.text((60, 70), "randomania", font=F(32), fill=(150, 150, 150))
def ov_paper(img, d, t): d.text((130, 80), "randomania", font=F(32, "comic"), fill=(150, 140, 120))
def ov_bp(img, d, t): pass
JOBS = {
    "hickirik": ("n_hickirik", [h0, h1, h2, h3, h4, h5, h6, h7], bg_white, ov_white, 146, dict(y=1560)),
    "muz": ("n_muz", [m0, m1, m2, m3, m4, m5, m6, m7, m8], bg_grid, ov_paper, 130, dict(y=1560, font="comic", size=66)),
    "fermuar": ("n_fermuar", [f0, f1, f2, f3, f4, f5, f6, f7], bg_bp, ov_bp, 92, dict(y=1500, hl=(255, 190, 60))),
    "petek": ("n_petek", [p0, p1, p2, p3, p4, p5, p6], bg_iso, ov_dark, 117, dict(y=1540, hl=(255, 190, 40))),
}
if __name__ == "__main__":
    k = sys.argv[1]; seg, sc, bg, ov, pb, ck = JOBS[k]
    render(sys.argv[2], T[k], seg, sc, bg, overlay_fn=ov, pad_base=pb, cap_kw=ck)
