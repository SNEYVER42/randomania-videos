"""Küresel bağlantılar: dönen dünya küresi, Singapur-New York yayı."""
import sys, json; sys.path.insert(0, "/home/claude/nar")
from engine import *
TEXT = json.load(open("/home/claude/nar/texts.json"))["ucus"]
rng = random.Random(5)
stars = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(.3, 1)) for _ in range(260)]
# basit kıta noktaları (yaklaşık lon/lat bulutları)
BLOBS = [(-100, 45, 25, 15), (-60, -15, 15, 20), (20, 5, 18, 22), (15, 50, 15, 8), (90, 50, 35, 15), (80, 22, 10, 8), (110, 0, 12, 8), (135, -25, 15, 10), (-40, 72, 12, 6)]
pts = []
for (lo, la, sx, sy) in BLOBS:
    for _ in range(900):
        x, y = rng.gauss(0, 1), rng.gauss(0, 1)
        if x * x + y * y < 2.2: pts.append((lo + x * sx, la + y * sy))
SIN = (103.99, 1.36); NYC = (-73.78, 40.64); IST = (28.8, 41.26)
CX, CY, R = W / 2, 900, 440
def proj(lon, lat, rot):
    lam = math.radians(lon - rot); phi = math.radians(lat); tilt = math.radians(-20)
    x = math.cos(phi) * math.sin(lam); y = math.sin(phi); z = math.cos(phi) * math.cos(lam)
    y2 = y * math.cos(tilt) - z * math.sin(tilt); z2 = y * math.sin(tilt) + z * math.cos(tilt)
    return CX + R * x, CY - R * y2, z2
def slerp(a, b, k):
    def v(p): lo, la = map(math.radians, p); return (math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la))
    A, B = v(a), v(b); dot = sum(x * y for x, y in zip(A, B)); om = math.acos(max(-1, min(1, dot)))
    s1 = math.sin((1 - k) * om) / math.sin(om); s2 = math.sin(k * om) / math.sin(om)
    P = [s1 * x + s2 * y for x, y in zip(A, B)]
    return math.degrees(math.atan2(P[1], P[0])), math.degrees(math.asin(P[2]))
def bgf(t):
    img = Image.new("RGB", (W, H), (4, 8, 22)); d = ImageDraw.Draw(img)
    for x, y, b in stars: c = int(120 + 120 * b * (0.7 + 0.3 * math.sin(t * 2 + x))); d.point((x, y), fill=(c, c, c))
    return img
def globe(img, d, rot, arc_k=0, plane=None, labels=True):
    glow = Image.new("RGB", (W, H)); g = ImageDraw.Draw(glow)
    g.ellipse((CX - R - 30, CY - R - 30, CX + R + 30, CY + R + 30), fill=(20, 60, 140))
    img.paste(ImageChops.add(img, glow.filter(ImageFilter.GaussianBlur(40))))
    d.ellipse((CX - R, CY - R, CX + R, CY + R), fill=(10, 30, 70))
    for lo in range(-180, 180, 30):
        line = [proj(lo, la, rot) for la in range(-90, 91, 6)]
        d.line([(x, y) for x, y, z in line if z > 0], fill=(24, 50, 100), width=2) if sum(z > 0 for _, _, z in line) > 1 else None
    for lon, lat in pts:
        x, y, z = proj(lon, lat, rot)
        if z > 0: c = int(60 + 140 * z); d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(c // 3, c, c // 1.3 if False else int(c * .8)))
    if arc_k > 0:
        n = 80; m = int(n * min(1, arc_k)); path = []
        for q in range(m + 1):
            lo, la = slerp(SIN, NYC, q / n); x, y, z = proj(lo, la, rot)
            h = 1 + 0.18 * math.sin(math.pi * q / n); path.append((CX + (x - CX) * h, CY + (y - CY) * h, z))
        vis = [(x, y) for x, y, z in path if z > -0.15]
        if len(vis) > 1:
            gl = Image.new("RGB", (W, H)); gd = ImageDraw.Draw(gl); gd.line(vis, fill=(255, 150, 40), width=14)
            img.paste(ImageChops.add(img, gl.filter(ImageFilter.GaussianBlur(10))))
            d.line(vis, fill=(255, 210, 120), width=6)
            hx, hy = vis[-1]; d.ellipse((hx - 14, hy - 14, hx + 14, hy + 14), fill=(255, 255, 255))
    if labels:
        for (lo, la), nm in ((SIN, "Singapur"), (NYC, "New York")):
            x, y, z = proj(lo, la, rot)
            if z > 0.05:
                d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=(255, 190, 60), outline=(255, 255, 255), width=4)
                d.text((x + 22, y - 22), nm, font=F(40), fill=(255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0))
def stat(d, ts, big, small, y=260):
    k = ease(ts / .5); d.text((W / 2, y + 30 * (1 - k)), big, font=F(120, "anton"), fill=(255, 200, 80), anchor="ma")
    d.text((W / 2, y + 150), small, font=F(44), fill=(220, 225, 240), anchor="ma")
ROT = lambda t: 60 - t * 4.5
def s0(img, d, ts, sd, t): globe(img, d, ROT(t)); d.text((W / 2, 200), "DÜNYANIN EN UZUN", font=F(70, "anton"), fill=(255, 255, 255), anchor="ma"); d.text((W / 2, 290), "DİREKT UÇUŞU?", font=F(110, "anton"), fill=(255, 200, 80), anchor="ma")
def s1(img, d, ts, sd, t): globe(img, d, ROT(t), arc_k=ts / sd); stat(d, ts, "SİNGAPUR → NEW YORK", "Singapore Airlines · aktarmasız")
def s2(img, d, ts, sd, t): globe(img, d, ROT(t), arc_k=1); stat(d, ts, f"{int(15300 * ease(ts / 1.5)):,} km".replace(",", "."), "yaklaşık mesafe")
def s3(img, d, ts, sd, t): globe(img, d, ROT(t), arc_k=1); stat(d, ts, f"{min(18, int(18 * ts / 1.2))}+ SAAT", "havada kesintisiz")
def s4(img, d, ts, sd, t):
    globe(img, d, ROT(t), arc_k=1)
    a = min(1, ts / sd) * 330; d.ellipse((W / 2 - 110, 210, W / 2 + 110, 430), outline=(80, 90, 120), width=14)
    d.arc((W / 2 - 110, 210, W / 2 + 110, 430), -90, -90 + a, fill=(255, 200, 80), width=14); d.text((W / 2, 320), "≈ 1 GÜN", font=F(46, "anton"), fill=(255, 255, 255), anchor="mm")
def s5(img, d, ts, sd, t):
    globe(img, d, ROT(t), arc_k=1, labels=False)
    k = ease(ts / .6); x0 = W / 2 - 330 + 40 * (1 - k); y = 340
    d.polygon([(x0, y), (x0 + 620, y - 20), (x0 + 680, y), (x0 + 620, y + 20)], fill=(235, 240, 250))
    d.polygon([(x0 + 260, y), (x0 + 420, y), (x0 + 300, y + 130), (x0 + 250, y + 130)], fill=(200, 210, 230))
    d.polygon([(x0 + 260, y), (x0 + 420, y), (x0 + 300, y - 130), (x0 + 250, y - 130)], fill=(200, 210, 230))
    d.polygon([(x0 + 20, y), (x0 + 80, y), (x0 + 40, y - 70)], fill=(200, 210, 230))
    d.text((W / 2, 200), "A350-900ULR", font=F(80, "anton"), fill=(255, 200, 80), anchor="ma")
def s6(img, d, ts, sd, t): globe(img, d, ROT(t), arc_k=1); d.text((W / 2, 230), "18 SAAT", font=F(130, "anton"), fill=(255, 200, 80), anchor="ma"); d.text((W / 2, 380), "dayanabilir misin?", font=F(56), fill=(255, 255, 255), anchor="ma")
def ov(img, d, t): d.text((60, 80), "randomania", font=F(34), fill=(140, 160, 210)); d.text((W - 60, 1850), "Kaynak: Singapore Airlines rota verileri (2026)", font=F(22), fill=(110, 120, 160), anchor="ra")
if __name__ == "__main__":
    render(sys.argv[1], TEXT, "n_ucus", [s0, s1, s2, s3, s4, s5, s6], bgf, overlay_fn=ov, pad_base=87, cap_kw=dict(y=1520))
