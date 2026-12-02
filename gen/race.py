"""Bilye Yarışı: bilyeler çivili uzun parkurdan düşer, kamera lideri takip eder."""
from common import *

NAMES = [["ATEŞ", "BUZ", "ŞİMŞEK", "ZEHİR", "GÖLGE", "ALTIN", "OKYANUS", "LAV"],
         ["KAPLAN", "PENGUEN", "KARTAL", "FLAMİNGO", "KURT", "PANDA", "TİLKİ", "BAYKUŞ"],
         ["ROKET", "KOMETA", "NEBULA", "AY", "YILDIZ", "ATOM", "LAZER", "TURBO"]]
COLS = [(255, 90, 40), (120, 210, 255), (255, 230, 60), (140, 255, 90), (170, 110, 255), (255, 200, 80), (40, 120, 255), (255, 60, 120)]
X0, X1 = 50, 670

def build(rnd, L):
    pegs = []
    y = 420; row = 0
    while y < L - 250:
        kind = rnd.random()
        if kind < .1 and y > 700:
            pegs.append(("bump", W / 2 + rnd.uniform(-150, 150), y + 40, 46)); y += 200; continue
        if kind < .2 and y > 700:
            pegs.append(("spin", W / 2 + rnd.choice([-150, 150]), y + 40, 120, rnd.choice([-3, 3]))); y += 220; continue
        sp = rnd.choice([70, 80, 90]); off = sp / 2 if row % 2 else 0
        x = X0 + 30 + off
        while x < X1 - 20:
            if rnd.random() > .06: pegs.append(("peg", x, y, 7))
            x += sp
        y += rnd.choice([75, 85, 95]); row += 1
    return pegs

def simulate(rnd, n, L, names):
    pegs = build(rnd, L)
    balls = [dict(x=W / 2 + (i - n / 2) * 28 + rnd.uniform(-3, 3), y=200 - (i % 2) * 20, vx=rnd.uniform(-40, 40), vy=0, r=15,
                  done=None, i=i) for i in range(n)]
    order = []; frames = []; ev = []
    SUB = 4; dt = 1 / FPS / SUB; G = 900
    for fr in range(75 * FPS):
        t = fr / FPS
        for s in range(SUB):
            tt = t + s * dt
            for b in balls:
                if b["done"] is not None: continue
                b["vy"] += G * dt; b["x"] += b["vx"] * dt; b["y"] += b["vy"] * dt
                if b["x"] < X0 + b["r"]: b["x"] = X0 + b["r"]; b["vx"] = abs(b["vx"]) * .7
                if b["x"] > X1 - b["r"]: b["x"] = X1 - b["r"]; b["vx"] = -abs(b["vx"]) * .7
                for p in pegs:
                    if abs(p[2] - b["y"]) > 140: continue
                    if p[0] in ("peg", "bump"):
                        dx, dy = b["x"] - p[1], b["y"] - p[2]; d = math.hypot(dx, dy); rs = b["r"] + p[3]
                        if 0 < d < rs:
                            nx, ny = dx / d, dy / d; vn = b["vx"] * nx + b["vy"] * ny
                            e = 1.25 if p[0] == "bump" else .55
                            if vn < 0: b["vx"] -= (1 + e) * vn * nx; b["vy"] -= (1 + e) * vn * ny; b["vx"] += rnd.uniform(-25, 25)
                            b["x"] = p[1] + nx * rs; b["y"] = p[2] + ny * rs
                            if p[0] == "bump": ev.append((tt, "bump", b["i"]))
                    else:
                        ang = p[4] * tt; L2 = p[3]
                        x1, y1 = p[1] - L2 * math.cos(ang), p[2] - L2 * math.sin(ang); x2, y2 = p[1] + L2 * math.cos(ang), p[2] + L2 * math.sin(ang)
                        ddx, ddy = x2 - x1, y2 - y1
                        u = max(0, min(1, ((b["x"] - x1) * ddx + (b["y"] - y1) * ddy) / (ddx * ddx + ddy * ddy)))
                        px, py = x1 + u * ddx, y1 + u * ddy; ex, ey = b["x"] - px, b["y"] - py; d = math.hypot(ex, ey)
                        if 0 < d < b["r"] + 6:
                            ex /= d; ey /= d; vn = b["vx"] * ex + b["vy"] * ey
                            if vn < 0: b["vx"] -= 1.6 * vn * ex; b["vy"] -= 1.6 * vn * ey
                            b["x"] = px + ex * (b["r"] + 6); b["y"] = py + ey * (b["r"] + 6)
                sp = math.hypot(b["vx"], b["vy"])
                if sp < 25: b["vx"] += rnd.choice([-1, 1]) * 120; b["vy"] -= 80
                if sp > 650: b["vx"] *= 650 / sp; b["vy"] *= 650 / sp
                if b["y"] > L: b["done"] = tt; order.append(b["i"]); ev.append((tt, "fin", len(order)))
            act = [b for b in balls if b["done"] is None]
            for i in range(len(act)):
                for j in range(i + 1, len(act)):
                    a_, b = act[i], act[j]; dx, dy = b["x"] - a_["x"], b["y"] - a_["y"]; d = math.hypot(dx, dy); rs = a_["r"] + b["r"]
                    if 0 < d < rs:
                        nx, ny = dx / d, dy / d; ov = (rs - d) / 2
                        a_["x"] -= nx * ov; a_["y"] -= ny * ov; b["x"] += nx * ov; b["y"] += ny * ov
                        rv = (b["vx"] - a_["vx"]) * nx + (b["vy"] - a_["vy"]) * ny
                        if rv < 0: a_["vx"] += rv * nx; a_["vy"] += rv * ny; b["vx"] -= rv * nx; b["vy"] -= rv * ny
        frames.append(dict(t=t, balls=[(b["x"], b["y"], b["i"], b["done"]) for b in balls], order=list(order)))
        if len(order) == n and t > balls[order[-1]]["done"] + 3.5: break
        if len(order) >= 1 and t > balls[order[0]]["done"] + 9: break
    return pegs, frames, ev, order

def make(seed, out):
    rnd = random.Random(seed)
    n = rnd.choice([5, 6, 7, 8]); names = rnd.choice(NAMES)
    ids = rnd.sample(range(8), n)
    nm = [names[i] for i in ids]; cl = [COLS[i] for i in ids]
    bg = rnd.choice(BGS)
    L = rnd.choice([5200, 6000, 6800])
    best = None
    for tr in range(8):
        r2 = random.Random(seed * 77 + tr)
        pegs, frames, ev, order = simulate(r2, n, L, nm)
        if not order: continue
        t1 = next(f["t"] for f in frames if f["order"])
        mid = frames[int(t1 * .5 * FPS)]
        leadmid = max(mid["balls"], key=lambda b: b[1])[2]
        best = (pegs, frames, ev, order, t1)
        if 22 < t1 < 45 and leadmid != order[0]: break
    pegs, frames, ev, order, t1 = best
    hook = rnd.choice(["Hangi bilye birinci?", "Birinciyi tahmin et!", "Bilyeni seç!"])
    wr = Writer(out); au = Audio(len(frames) / FPS)
    conf = confetti(rnd, cl)
    camy = 0
    for f in frames:
        t = f["t"]
        act = [b for b in f["balls"] if b[3] is None]
        target = (max(b[1] for b in act) if act else L) - 560
        camy += (max(0, min(L + 300 - H, target)) - camy) * .12
        img = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(img)
        glow = Image.new("RGB", (W, H)); g = ImageDraw.Draw(glow)
        for p in pegs:
            y = p[2] - camy
            if not -150 < y < H + 150: continue
            if p[0] == "peg": d.ellipse((p[1] - 7, y - 7, p[1] + 7, y + 7), fill=(150, 150, 170))
            elif p[0] == "bump": g.ellipse((p[1] - p[3], y - p[3], p[1] + p[3], y + p[3]), outline=(255, 80, 200), width=6)
            else:
                ang = p[4] * t; L2 = p[3]
                g.line((p[1] - L2 * math.cos(ang), y - L2 * math.sin(ang), p[1] + L2 * math.cos(ang), y + L2 * math.sin(ang)), fill=(80, 220, 255), width=10)
        fy = L - camy
        if -50 < fy < H + 50:
            for q in range(0, W, 40): d.rectangle((q, fy, q + 20, fy + 20), fill=(255, 255, 255)); d.rectangle((q + 20, fy + 20, q + 40, fy + 40), fill=(255, 255, 255))
        d.line((X0, 0, X0, H), fill=(60, 60, 80), width=4); d.line((X1, 0, X1, H), fill=(60, 60, 80), width=4)
        for (x, y, i, dn) in f["balls"]:
            if dn is None: g.ellipse((x - 19, y - camy - 19, x + 19, y - camy + 19), fill=cl[i])
        img = glow_add(img, glow, 9); d = ImageDraw.Draw(img)
        for (x, y, i, dn) in f["balls"]:
            if dn is not None: continue
            y -= camy
            d.ellipse((x - 15, y - 15, x + 15, y + 15), fill=cl[i]); d.ellipse((x - 8, y - 9, x - 2, y - 3), fill=(255, 255, 255))
        # leaderboard
        rank = list(f["order"]) + sorted([b[2] for b in act], key=lambda i: -f["balls"][i][1])
        d.rectangle((0, 0, W, 150), fill=bg)
        for pos, i in enumerate(rank):
            x = 18 + (pos % 4) * 176; y = 28 + (pos // 4) * 52
            fin = i in f["order"]
            d.ellipse((x, y + 6, x + 22, y + 28), fill=cl[i])
            d.text((x + 30, y + 4), f"{pos + 1}. {nm[i]}", font=F(22), fill=(255, 255, 255) if fin else (170, 170, 185))
        prog = 0 if not act else max(b[1] for b in act) / L
        d.rectangle((20, 140, 20 + (W - 40) * min(1, prog if f["order"] == [] else 1), 146), fill=(255, 255, 255))
        if t < 3.5: ctext(d, 200, hook, F(52), (255, 255, 255))
        for k_, (tt, kind, v) in enumerate(ev):
            pass
        watermark(d)
        if f["order"] and t - next(fr2["t"] for fr2 in frames if fr2["order"]) < 2.5:
            w0 = f["order"][0]; ctext(d, 560, f"{nm[w0]} BİRİNCİ!", F(60), cl[w0])
        if len(f["order"]) == n or (f["order"] and t > t1 + 20):
            tend = t
        wr.add(img)
    # final card: 3s podium
    last = img
    for q in range(int(3.5 * FPS)):
        t = frames[-1]["t"] + q / FPS
        k = min(1, q / 12)
        img = Image.blend(last, Image.new("RGB", (W, H)), .7 * k); d = ImageDraw.Draw(img)
        draw_confetti(d, conf, q / FPS, t)
        ctext(d, 330, "SONUÇ", F(70), (255, 255, 255))
        for pos, i in enumerate(order[:3]):
            ctext(d, 450 + pos * 100, f"{pos + 1}. {nm[i]}", F(64 - pos * 8), cl[i])
        ctext(d, 820, "Tahminin tuttu mu?", F(40), (220, 220, 220)); watermark(d)
        wr.add(img)
    au = Audio(len(frames) / FPS + 4); last_b = -1
    for (tt, kind, v) in ev:
        if kind == "bump":
            if tt - last_b < .05: continue
            last_b = tt; au.beep(tt, 700, .1, .15)
        else: au.chord(tt, 880 if v == 1 else 440 + v * 30, .2 if v == 1 else .08)
    au.fanfare(frames[-1]["t"])
    for q in range(int(len(frames) / FPS * 4)): au.tick(q / 4 + .1)
    wr.finish(au.a)
    return dict(kind="race", title="BİLYE YARIŞI", winner=nm[order[0]],
                caption=f"{n} bilye, tek parkur, tek kazanan 🏁\nBilyeni seç, yoruma yaz 👇 Sonuna kadar izle!",
                tags="#bilyeyarışı #marblerace #simülasyon #satisfying #keşfet #reels")
