"""Son Kalan: canlı (HP) toplar çarpıştıkça can kaybeder, dikenli duvar hasar verir, son kalan kazanır."""
from common import *

NAMES = [["ATEŞ", "BUZ", "ŞİMŞEK", "TOPRAK", "RÜZGAR", "SU", "GÖLGE", "IŞIK", "ZEHİR", "DEMİR"],
         ["ASLAN", "KÖPEKBALIĞI", "AYI", "KOBRA", "GORİL", "TİMSAH", "KARTAL", "KURT", "BOĞA", "AKREP"],
         ["ŞÖVALYE", "NİNJA", "KORSAN", "BÜYÜCÜ", "ROBOT", "SAMURAY", "VİKİNG", "OKÇU", "GLADYATÖR", "CASUS"]]
COLS = [(255, 90, 40), (120, 210, 255), (255, 230, 60), (190, 140, 80), (170, 255, 200), (40, 120, 255), (150, 110, 200),
        (255, 255, 210), (140, 255, 60), (180, 190, 200)]
CX, CY, R = W / 2, 660, 300

def simulate(rnd, n, dmg, spike_n):
    balls = []
    for i in range(n):
        a = 2 * math.pi * i / n; r = rnd.uniform(16, 30)
        sp = rnd.uniform(180, 300) * (24 / r) ** .5
        b2 = rnd.uniform(0, 6.28)
        balls.append(dict(x=CX + 170 * math.cos(a), y=CY + 170 * math.sin(a), vx=sp * math.cos(b2), vy=sp * math.sin(b2), r=r, hp=100.0, i=i, dead=None, m=r * r))
    spikes = [rnd.uniform(0, 6.28) for _ in range(spike_n)]; sw = rnd.choice([-.6, .6])
    frames, ev = [], []; SUB = 3; dt = 1 / FPS / SUB; end_t = None
    for fr in range(70 * FPS):
        t = fr / FPS
        for s in range(SUB):
            tt = t + s * dt
            al = [b for b in balls if b["dead"] is None]
            for b in al:
                b["x"] += b["vx"] * dt; b["y"] += b["vy"] * dt
                dx, dy = b["x"] - CX, b["y"] - CY; d = math.hypot(dx, dy)
                if d > R - b["r"]:
                    nx, ny = dx / d, dy / d; vn = b["vx"] * nx + b["vy"] * ny
                    if vn > 0:
                        b["vx"] -= 2 * vn * nx; b["vy"] -= 2 * vn * ny
                        ang = math.atan2(dy, dx)
                        for sa in spikes:
                            if abs((ang - (sa + sw * tt) + math.pi) % 6.28318 - math.pi) < .22:
                                b["hp"] -= 12; ev.append((tt, "spike", b["i"]))
                    b["x"] = CX + nx * (R - b["r"]); b["y"] = CY + ny * (R - b["r"])
            for i in range(len(al)):
                for j in range(i + 1, len(al)):
                    a_, b = al[i], al[j]; dx, dy = b["x"] - a_["x"], b["y"] - a_["y"]; d = math.hypot(dx, dy); rs = a_["r"] + b["r"]
                    if 0 < d < rs:
                        nx, ny = dx / d, dy / d; ov = (rs - d) / 2
                        a_["x"] -= nx * ov; a_["y"] -= ny * ov; b["x"] += nx * ov; b["y"] += ny * ov
                        rv = (b["vx"] - a_["vx"]) * nx + (b["vy"] - a_["vy"]) * ny
                        if rv < 0:
                            ma, mb = a_["m"], b["m"]; jimp = -2 * rv / (1 / ma + 1 / mb)
                            a_["vx"] -= jimp / ma * nx; a_["vy"] -= jimp / ma * ny; b["vx"] += jimp / mb * nx; b["vy"] += jimp / mb * ny
                            hit = -rv * dmg
                            crit = rnd.random() < .08
                            a_["hp"] -= hit * (mb / (ma + mb)) * 2 * (2 if crit else 1); b["hp"] -= hit * (ma / (ma + mb)) * 2
                            ev.append((tt, "crit" if crit else "hit", a_["i"]))
            for b in al:
                sp = math.hypot(b["vx"], b["vy"]); tg = 260 * (24 / b["r"]) ** .5
                if sp < tg * .8: b["vx"] *= 1.01; b["vy"] *= 1.01
                if sp > tg * 1.6: b["vx"] *= .99; b["vy"] *= .99
                if b["hp"] <= 0 and b["dead"] is None: b["dead"] = tt; b["hp"] = 0; ev.append((tt, "dead", b["i"]))
        alive = [b for b in balls if b["dead"] is None]
        frames.append(dict(t=t, balls=[(b["x"], b["y"], b["r"], b["hp"], b["i"], b["dead"]) for b in balls], sa=[sa + sw * t for sa in spikes]))
        if len(alive) <= 1 and end_t is None: end_t = t
        if end_t is not None and t > end_t + 4: break
    win = alive[0]["i"] if alive else max(balls, key=lambda b: b["dead"])["i"]
    return frames, ev, win, end_t

def make(seed, out):
    rnd = random.Random(seed)
    n = rnd.choice([5, 6, 7, 8]); names = rnd.choice(NAMES)
    ids = rnd.sample(range(10), n); nm = [names[i] for i in ids]; cl = [COLS[i] for i in ids]
    bg = rnd.choice(BGS); spike_n = rnd.choice([0, 2, 3])
    dmg = .035
    for tr in range(10):
        frames, ev, win, end_t = simulate(random.Random(seed * 31 + tr), n, dmg, spike_n)
        if end_t is None: dmg *= 1.4; continue
        if end_t < 25: dmg *= .7; continue
        if end_t > 50: dmg *= 1.3; continue
        break
    if end_t is None: end_t = frames[-1]["t"] - 4
    hook = rnd.choice(["Son kalan kim?", "Savaşçını seç!", "Kim hayatta kalır?"])
    wr = Writer(out); au = Audio(len(frames) / FPS + 1)
    conf = confetti(rnd, cl)
    parts = []
    deaths = {e[2]: e[0] for e in ev if e[1] == "dead"}
    for f in frames:
        t = f["t"]
        for i, dt_ in deaths.items():
            if abs(t - dt_) < .5 / FPS + 1e-9 or (0 <= t - dt_ < 1 / FPS):
                b = f["balls"][i]
                for q in range(30):
                    a = rnd.uniform(0, 6.28); parts.append([b[0], b[1], math.cos(a) * rnd.uniform(60, 300), math.sin(a) * rnd.uniform(60, 300), cl[i], t])
        for p in parts: p[0] += p[2] / FPS; p[1] += p[3] / FPS; p[2] *= .95; p[3] *= .95
        parts = [p for p in parts if t - p[5] < 1]
        img = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(img)
        glow = Image.new("RGB", (W, H)); g = ImageDraw.Draw(glow)
        g.ellipse((CX - R, CY - R, CX + R, CY + R), outline=(255, 255, 255), width=6)
        for sa in f["sa"]:
            for q in range(5):
                a = sa - .2 + q * .1
                bx, by = CX + R * math.cos(a), CY + R * math.sin(a)
                g.polygon([(bx + 8 * math.sin(a), by - 8 * math.cos(a)), (bx - 8 * math.sin(a), by + 8 * math.cos(a)),
                           (CX + (R - 26) * math.cos(a), CY + (R - 26) * math.sin(a))], fill=(255, 40, 40))
        for (x, y, r, hp, i, dn) in f["balls"]:
            if dn is None: g.ellipse((x - r - 4, y - r - 4, x + r + 4, y + r + 4), fill=scale(cl[i], .8))
        img = glow_add(img, glow, 10); d = ImageDraw.Draw(img)
        for (x, y, r, hp, i, dn) in f["balls"]:
            if dn is not None: continue
            d.ellipse((x - r, y - r, x + r, y + r), fill=cl[i])
            s_ = str(int(math.ceil(hp))); fn = F(max(14, r * .9)); tw = d.textlength(s_, font=fn)
            d.text((x - tw / 2, y - r * .55), s_, font=fn, fill=(20, 20, 30))
        for p in parts:
            k = 1 - (t - p[5]); d.rectangle((p[0] - 3, p[1] - 3, p[0] + 3, p[1] + 3), fill=scale(p[4], k))
        # HP list
        order = sorted(range(n), key=lambda i: (f["balls"][i][5] is not None, -f["balls"][i][3]))
        for pos, i in enumerate(order):
            x = 20 + (pos % 2) * 350; y = 990 + (pos // 2) * 44
            hp = f["balls"][i][3]; dead = f["balls"][i][5] is not None
            d.text((x, y), nm[i], font=F(22), fill=(90, 90, 100) if dead else cl[i])
            d.rectangle((x + 170, y + 6, x + 330, y + 22), outline=(80, 80, 90))
            if hp > 0: d.rectangle((x + 170, y + 6, x + 170 + 160 * hp / 100, y + 22), fill=cl[i])
        if t < 3.5: ctext(d, 120, hook, F(56), (255, 255, 255)); ctext(d, 200, "Sayı = can. Büyük top daha sert vurur", F(26), (190, 190, 200))
        else:
            for i, dt_ in deaths.items():
                if 0 <= t - dt_ < 1.4 and t < end_t: ctext(d, 150, f"{nm[i]} ELENDİ!", F(50), cl[i])
            alive_n = sum(1 for b in f["balls"] if b[5] is None)
            if t < end_t and alive_n == 2 and not any(0 <= t - dt_ < 1.4 for dt_ in deaths.values()): ctext(d, 150, "SON İKİ!", F(56), (255, 255, 255))
        watermark(d)
        if t >= end_t:
            k = min(1, (t - end_t) / .4)
            img = Image.blend(img, Image.new("RGB", (W, H)), .55 * k); d = ImageDraw.Draw(img)
            draw_confetti(d, conf, t - end_t, t)
            ctext(d, 520, nm[win], F(min(100, 1000 // max(5, len(nm[win]))) * (.6 + .4 * k)), cl[win])
            ctext(d, 650, "HAYATTA KALDI!", F(64), (255, 255, 255))
            if t - end_t > 1.2: ctext(d, 760, "Tahminin tuttu mu?", F(40), (220, 220, 220))
        wr.add(img)
    last = -1
    for (tt, kind, i) in ev:
        if kind in ("hit", "spike", "crit"):
            if tt - last < .04: continue
            last = tt
            au.beep(tt, {"hit": 260 + i * 40, "spike": 1200, "crit": 1600}[kind], .07, .2 if kind == "crit" else .15)
            if kind == "crit": au.crack(tt, .2)
        else: au.drop(tt); au.crack(tt)
    au.fanfare(end_t)
    wr.finish(au.a)
    return dict(kind="survival", title="SON KALAN", winner=nm[win],
                caption=f"{n} savaşçı, tek arena, tek kazanan ⚔️\nSavaşçını seç, yoruma yaz 👇 Son kalan kim olacak?",
                tags="#sonkalan #simülasyon #kimkazanır #satisfying #keşfet #reels")
