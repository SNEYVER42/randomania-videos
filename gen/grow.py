"""Büyüyen Top: her zıplamada büyür ve nota yükselir, kabı doldurunca biter. Mod 'trail': her çarpma noktasından topa ip bağlanır (string art)."""
from common import *

SCALE = [0, 2, 4, 5, 7, 9, 11]
def note(i, base=262):
    o, s = divmod(i, 7); return base * 2 ** (o + SCALE[s] / 12)

def make(seed, out):
    rnd = random.Random(seed)
    mode = rnd.choice(["grow", "grow", "trail"])
    shape = rnd.choice(["circle", "circle", "square", "hex"])
    CX, CY, R = W / 2, 640, 300
    pal = PALETTES[rnd.choice(list(PALETTES))]
    bg = rnd.choice(BGS + [(245, 242, 235)]); light = sum(bg) > 400
    ink = (25, 25, 30) if light else (240, 240, 245)
    G = rnd.uniform(700, 1100)
    ball = dict(x=CX + rnd.uniform(-80, 80), y=CY - 150, vx=rnd.uniform(-260, 260), vy=0, r=rnd.choice([8, 10, 12]))
    growk = rnd.uniform(1.04, 1.08) if mode == "grow" else 1.0
    if shape == "hex":
        poly = [(CX + R * math.cos(i * math.pi / 3), CY + R * math.sin(i * math.pi / 3)) for i in range(6)]
    elif shape == "square":
        poly = [(CX - R, CY - R), (CX + R, CY - R), (CX + R, CY + R), (CX - R, CY + R)]
    else: poly = None
    edges = []
    if poly:
        for i in range(len(poly)):
            a, b = poly[i], poly[(i + 1) % len(poly)]
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; nx, ny = CX - mx, CY - my; l = math.hypot(nx, ny)
            edges.append((a, nx / l, ny / l))
    fan = False
    bounces = 0; hits = []; end_t = None; trail = []
    dur_max = 50 if mode == "grow" else rnd.choice([30, 36, 42])
    hook = {"grow": rnd.choice(["Kaç zıplamada doldurur?", "Her zıplamada büyüyor...", "Sonunu tahmin et!"]),
            "trail": rnd.choice(["Sonunda ne şekil çıkacak?", "Her çarpma yeni bir ip", "Bu desen nasıl bitecek?"])}[mode]
    wr = Writer(out); au = Audio(dur_max + 6); SUB = 4; dt = 1 / FPS / SUB
    conf = confetti(rnd, pal)
    inradius = R if not poly else R * math.cos(math.pi / len(poly))
    for fr in range(int((dur_max + 5) * FPS)):
        t = fr / FPS
        if end_t is None:
            for s in range(SUB):
                b = ball; b["vy"] += G * dt; b["x"] += b["vx"] * dt; b["y"] += b["vy"] * dt
                hit = None
                if poly is None:
                    dx, dy = b["x"] - CX, b["y"] - CY; d = math.hypot(dx, dy)
                    if d > R - b["r"]:
                        nx, ny = dx / d, dy / d; vn = b["vx"] * nx + b["vy"] * ny
                        if vn > 0: b["vx"] -= 2 * vn * nx; b["vy"] -= 2 * vn * ny; hit = (CX + nx * R, CY + ny * R)
                        b["x"] = CX + nx * (R - b["r"]); b["y"] = CY + ny * (R - b["r"])
                else:
                    for (a, nx, ny) in edges:
                        dist = (b["x"] - a[0]) * nx + (b["y"] - a[1]) * ny
                        if dist < b["r"]:
                            vn = b["vx"] * nx + b["vy"] * ny
                            if vn < 0: b["vx"] -= 2 * vn * nx; b["vy"] -= 2 * vn * ny; hit = (b["x"] - nx * b["r"], b["y"] - ny * b["r"])
                            b["x"] += (b["r"] - dist) * nx; b["y"] += (b["r"] - dist) * ny
                if hit:
                    bounces += 1; tt = t + s * dt
                    sp = math.hypot(b["vx"], b["vy"])
                    if sp < 600: b["vx"] *= 600 / sp; b["vy"] *= 600 / sp
                    b["vx"] += rnd.uniform(-30, 30)
                    if mode == "grow":
                        b["r"] = min(inradius, b["r"] * growk + .6)
                        au.beep(tt, note(min(30, bounces // 2)), .18, .2, 14)
                        if b["r"] >= inradius * .97: end_t = tt
                    else:
                        hits.append((hit, pal[len(hits) % len(pal)])); au.beep(tt, note(rnd.randint(0, 14)), .25, .14, 10)
            if mode == "grow":
                trail.append((ball["x"], ball["y"], ball["r"])); trail = trail[-6:]
            if t >= dur_max and end_t is None: end_t = t
        img = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(img)
        glow = Image.new("RGB", (W, H)); g = ImageDraw.Draw(glow)
        col = pal[min(len(pal) - 1, bounces // 8)] if mode == "grow" else pal[0]
        if poly: g.polygon(poly, outline=col, width=8)
        else: g.ellipse((CX - R, CY - R, CX + R, CY + R), outline=col, width=8)
        if not light: img = glow_add(img, glow, 12)
        d = ImageDraw.Draw(img)
        if poly: d.polygon(poly, outline=ink, width=3)
        else: d.ellipse((CX - R, CY - R, CX + R, CY + R), outline=ink, width=3)
        b = ball
        if mode == "trail":
            for (hp, c) in hits[-160:]: d.line((hp[0], hp[1], b["x"], b["y"]), fill=c, width=2)
        else:
            for q, (x, y, r) in enumerate(trail[:-1]):
                d.ellipse((x - r, y - r, x + r, y + r), outline=scale(col, .3 + q * .1), width=2)
        d.ellipse((b["x"] - b["r"], b["y"] - b["r"], b["x"] + b["r"], b["y"] + b["r"]), fill=col if mode == "grow" else ink)
        if mode == "grow":
            pct = 100 * b["r"] / inradius
            ctext(d, 990, f"Zıplama: {bounces}", F(44), ink); ctext(d, 1050, f"Doluluk: %{pct:.0f}", F(32), scale(ink, .7))
        else:
            ctext(d, 990, f"İp sayısı: {len(hits)}", F(44), ink)
        if t < 3.5: ctext(d, 170, hook, F(50 if len(hook) < 22 else 40), ink)
        ctext(d, 1215, "@randomania.tr", F(24), scale(ink, .45))
        if end_t and t >= end_t:
            if not fan: au.fanfare(end_t); fan = True
            k = min(1, (t - end_t) / .4)
            img = Image.blend(img, Image.new("RGB", (W, H), bg), .45 * k); d = ImageDraw.Draw(img)
            if mode == "grow":
                draw_confetti(d, conf, t - end_t, t)
                ctext(d, 140, "DOLDU!" if b["r"] >= inradius * .97 else "SÜRE BİTTİ!", F(96 * (.6 + .4 * k)), ink)
                ctext(d, 260, f"{bounces} zıplama", F(56), col)
                if t - end_t > 1.2: ctext(d, 1110, "Tahminin kaçtı?", F(36), ink)
            else:
                ctext(d, 140, "İŞTE DESEN!", F(80 * (.6 + .4 * k)), ink)
                if t - end_t > 1.2: ctext(d, 1110, "Neye benziyor? Yorumla 👇".replace(" 👇", ""), F(36), ink)
            if t > end_t + 4: break
        wr.add(img)
    wr.finish(au.a)
    if mode == "grow":
        return dict(kind="grow", title="BÜYÜYEN TOP", caption="Her zıplamada biraz daha büyüyor 🎵\nSence kaç zıplamada kabı doldurur? Sayını yaz 👇",
                    tags="#oddlysatisfying #fizik #müzik #simülasyon #keşfet #reels")
    return dict(kind="trail", title="İP SANATI", caption="Top her çarptığı yere bir ip bağlıyor 🧵\nSonunda ortaya çıkan desen neye benziyor? 👇",
                tags="#stringart #oddlysatisfying #sanat #simülasyon #keşfet #reels")
