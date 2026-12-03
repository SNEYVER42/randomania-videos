import sys, json; sys.path.insert(0, "/home/claude/nar")
from engine import *
TEXT = json.load(open("/home/claude/nar/texts.json"))["plaka"]
geo = json.load(open("/home/claude/geo/tr-cities.json"))
LON0, LON1, LAT0, LAT1 = 25.6, 44.9, 35.7, 42.2
SX = (W - 60) / (LON1 - LON0); SY = SX * 1.25; OX, OY = 30, 720
def P(lon, lat): return (OX + (lon - LON0) * SX, OY + (LAT1 - lat) * SY)
prov = {}
for f in geo["features"]:
    g = f["geometry"]; cs = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    prov[f["properties"]["name"]] = [[P(x, y) for x, y in poly[0][::2]] for poly in cs]
def cen(n):
    pts = max(prov[n], key=len); return sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
NEW = ["Aksaray", "Bayburt", "Karaman", "Kırıkkale", "Batman", "Şırnak", "Bartın", "Ardahan", "Iğdır", "Yalova", "Karabük", "Kilis", "Osmaniye", "Düzce"]
OLD = [n for n in prov if n not in NEW]
BG = (10, 22, 40); LAND = (40, 58, 84); EDGE = (86, 108, 140)
PURPLE = (150, 80, 230); ORANGE = (255, 140, 40); GREEN = (60, 200, 120); RED = (235, 60, 70); YEL = (255, 214, 10)
rng = random.Random(3); COLS = {n: mix(PURPLE, (90, 120, 240), rng.random()) for n in prov}
base = Image.new("RGB", (W, H), BG); bd = ImageDraw.Draw(base)
for y in range(0, H, 60): bd.line((0, y, W, y), fill=(14, 30, 52))
for x in range(0, W, 60): bd.line((x, 0, x, H), fill=(14, 30, 52))
def bgf(t): return base.copy()
def fill(d, n, c, lift=0):
    for poly in prov[n]:
        if lift: d.polygon([(x + 5, y + 9) for x, y in poly], fill=(5, 10, 20))
        d.polygon([(x, y - lift) for x, y in poly], fill=c, outline=EDGE)
def map_all(d, colf):
    for n in prov: fill(d, n, colf(n))
def badge(d, x, y, txt, col, k=1.0, size=56):
    if k <= 0: return
    f = F(size * (0.6 + 0.4 * ease(k)), "archivo"); tw = d.textlength(txt, font=f)
    d.rounded_rectangle((x - tw / 2 - 18, y - size * .65, x + tw / 2 + 18, y + size * .65), radius=16, fill=col, outline=(255, 255, 255), width=4)
    d.text((x, y), txt, font=f, fill=(255, 255, 255), anchor="mm")
def header(d, a, b=None, col=YEL):
    d.text((60, 150), a, font=F(78, "archivo"), fill=(255, 255, 255))
    if b: d.text((60, 250), b, font=F(78, "archivo"), fill=col)
def plate(d, y, k, code="34", rest="RND 2026"):
    x0, x1 = 120, W - 120; h = 190; yy = y + 60 * (1 - ease(k))
    d.rounded_rectangle((x0, yy, x1, yy + h), radius=22, fill=(250, 250, 250), outline=(20, 20, 20), width=8)
    d.rectangle((x0 + 8, yy + 8, x0 + 110, yy + h - 8), fill=(20, 60, 180)); d.text((x0 + 59, yy + h - 40), "TR", font=F(44, "archivo"), fill=(255, 255, 255), anchor="mm")
    d.text((x0 + 300, yy + h / 2), code, font=F(120, "archivo"), fill=(20, 20, 20), anchor="mm")
    d.text((x0 + 600, yy + h / 2), rest, font=F(100, "archivo"), fill=(20, 20, 20), anchor="mm")

def s0(img, d, ts, sd, t):
    map_all(d, lambda n: LAND)
    fill(d, "Ankara", RED, 10 * ease(ts / .4)); fill(d, "İstanbul", RED, 10 * ease((ts - .6) / .4))
    badge(d, *cen("Ankara"), "06", RED, ts / .4); x, y = cen("İstanbul"); badge(d, x + 40, y - 70, "34", RED, (ts - .6) / .4)
    header(d, "Ankara neden 06?", "İstanbul neden 34?")
def s1(img, d, ts, sd, t):
    map_all(d, lambda n: scale(LAND, .7))
    for i, ch in enumerate("ALFABE"):
        k = ease((ts - i * .12) / .3); x = 115 + i * 170
        d.rounded_rectangle((x - 75, 820 - 40 * k, x + 75, 970 - 40 * k), radius=18, fill=YEL if k > .5 else (60, 70, 90))
        d.text((x, 895 - 40 * k), ch, font=F(110, "archivo"), fill=(20, 20, 30), anchor="mm")
    header(d, "Cevap:", "ALFABE")
def s2(img, d, ts, sd, t):
    order = sorted(OLD, key=lambda n: tupper(n).replace("Ç", "C~").replace("Ş", "S~").replace("İ", "I~").replace("Ğ", "G~").replace("Ö", "O~").replace("Ü", "U~"))
    m = int(len(order) * min(1, ts / (sd * .8)))
    shown = set(order[:m])
    map_all(d, lambda n: COLS[n] if n in shown else LAND)
    header(d, "1962", f"{len(OLD)} il → A'dan Z'ye")
    badge(d, W - 200, 470, f"{m}", PURPLE, 1, 64)
def s3(img, d, ts, sd, t):
    map_all(d, lambda n: COLS[n] if n in OLD else LAND)
    fill(d, "Adana", GREEN, 10); badge(d, *cen("Adana"), "01", GREEN, ts / .4)
    if ts > sd * .45: fill(d, "Zonguldak", ORANGE, 10); badge(d, *cen("Zonguldak"), "67", ORANGE, (ts - sd * .45) / .4)
    header(d, "İlk: Adana", "Son: Zonguldak")
def s4(img, d, ts, sd, t):
    map_all(d, lambda n: scale(COLS[n], .6) if n in OLD else LAND)
    names = ["Adana", "Adıyaman", "Afyon", "Ağrı", "Amasya", "Ankara"]
    for i, n in enumerate(names):
        k = ease((ts - i * .25) / .3); y = 330 + i * 92
        if k <= 0: continue
        col = RED if n == "Ankara" else (230, 230, 240)
        d.text((80 - 40 * (1 - k), y), f"{i + 1:02d}", font=F(64, "archivo"), fill=col); d.text((240, y + 4), n, font=F(58), fill=col)
    if ts > 1.5: fill(d, "Ankara", RED, 12); badge(d, *cen("Ankara"), "06", RED, (ts - 1.5) / .4)
def s5(img, d, ts, sd, t):
    map_all(d, lambda n: COLS[n] if n in OLD else LAND)
    fill(d, "Aksaray", ORANGE, 12 * ease(ts / .4)); x, y = cen("Aksaray"); badge(d, x, y - 80, "68 ?", ORANGE, ts / .4, 64)
    header(d, "Peki Aksaray", "neden 68?", ORANGE)
def s6(img, d, ts, sd, t):
    map_all(d, lambda n: COLS[n] if n in OLD else LAND)
    m = int(len(NEW) * min(1, ts / (sd * .75)))
    for i, n in enumerate(NEW[:m]):
        fill(d, n, ORANGE, 8); x, y = cen(n); badge(d, x, y, str(68 + i), ORANGE, 1, 34)
    header(d, "Sonradan il oldu,", "listenin sonuna eklendi", ORANGE)
def s7(img, d, ts, sd, t):
    map_all(d, lambda n: scale(COLS[n], .5) if n in OLD else scale(ORANGE, .55))
    fill(d, "Düzce", RED, 14); x, y = cen("Düzce"); badge(d, x + 20, y - 90, "81", RED, ts / .4, 80)
    header(d, "En son gelen:", "Düzce · 1999", RED)
def s8(img, d, ts, sd, t):
    map_all(d, lambda n: scale(COLS[n], .35) if n in OLD else scale(ORANGE, .35))
    plate(d, 860, ts / .5, "??"); header(d, "Senin plakan", "kaç?")
def s9(img, d, ts, sd, t):
    map_all(d, lambda n: scale(COLS[n], .35) if n in OLD else scale(ORANGE, .35))
    codes = ["06", "34", "35", "16", "01", "81"]
    plate(d, 860, 1, codes[int(ts * 3) % len(codes)]); header(d, "Yorumlara", "yaz! 👇".replace(" 👇", ""))
def ov(img, d, t):
    d.text((60, 70), "randomania", font=F(34), fill=(160, 170, 200))
    d.text((W - 60, 1850), "Kaynak: plaka kodları, il kuruluş tarihleri", font=F(22), fill=(110, 120, 150), anchor="ra")
if __name__ == "__main__":
    render(sys.argv[1], TEXT, "n_plaka", [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9], bgf, overlay_fn=ov, pad_base=98)
