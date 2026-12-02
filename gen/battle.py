"""Renk Savaşı: takımlar çarpışarak birbirini kendi rengine çevirir."""
from common import *

THEMES = [
    ("RENK", ["KIRMIZI", "MAVİ", "YEŞİL", "SARI", "MOR", "TURUNCU"], "neon"),
    ("MEYVE", ["ÇİLEK", "ERİK", "KİVİ", "MUZ", "ÜZÜM", "PORTAKAL"], "neon"),
    ("GEZEGEN", ["MARS", "NEPTÜN", "DÜNYA", "GÜNEŞ", "VENÜS", "JÜPİTER"], "sunset"),
    ("HAYVAN", ["TİLKİ", "BALİNA", "KURBAĞA", "ARI", "AHTAPOT", "KAPLAN"], "neon"),
    ("TATLI", ["LOKUM", "BÖĞÜRTLEN", "FISTIK", "LİMON", "LAVANTA", "KABAK"], "pastel"),
]

def simulate(rnd, k, R0, conv, shape):
    per = 48 // k
    balls = []
    for t in range(k):
        for _ in range(per):
            a = rnd.uniform(0, 2 * math.pi); rr = rnd.uniform(0, R0 - 60)
            b = rnd.uniform(0, 2 * math.pi); sp = rnd.uniform(160, 240)
            balls.append(dict(x=W / 2 + rr * math.cos(a), y=660 + rr * math.sin(a), vx=sp * math.cos(b), vy=sp * math.sin(b), r=13, team=t))
    frames, ev = [], []
    star, next_star = None, 4.0
    SUB = 3; dt = 1 / FPS / SUB; R = R0; winner = end_t = None
    CX, CY = W / 2, 660
    for fr in range(60 * FPS):
        t = fr / FPS
        if t > 24: R = max(160, R0 - (t - 24) * 6)
        if star is None and t >= next_star:
            a = rnd.uniform(0, 2 * math.pi); rr = rnd.uniform(0, R - 60)
            star = (CX + rr * math.cos(a), CY + rr * math.sin(a))
        for s in range(SUB):
            for b in balls:
                b["x"] += b["vx"] * dt; b["y"] += b["vy"] * dt
                if shape == "circle":
                    dx, dy = b["x"] - CX, b["y"] - CY; d = math.hypot(dx, dy)
                    if d > R - b["r"]:
                        nx, ny = dx / d, dy / d; vn = b["vx"] * nx + b["vy"] * ny
                        if vn > 0: b["vx"] -= 2 * vn * nx; b["vy"] -= 2 * vn * ny
                        b["x"] = CX + nx * (R - b["r"]); b["y"] = CY + ny * (R - b["r"])
                else:
                    for ax, c0 in (("x", CX), ("y", CY)):
                        v = "v" + ax
                        if b[ax] > c0 + R - b["r"]: b[ax] = c0 + R - b["r"]; b[v] = -abs(b[v])
                        if b[ax] < c0 - R + b["r"]: b[ax] = c0 - R + b["r"]; b[v] = abs(b[v])
            n = len(balls)
            for i in range(n):
                a_ = balls[i]
                for j in range(i + 1, n):
                    b = balls[j]
                    dx, dy = b["x"] - a_["x"], b["y"] - a_["y"]; rs = a_["r"] + b["r"]
                    if abs(dx) > rs or abs(dy) > rs: continue
                    d = math.hypot(dx, dy)
                    if d == 0 or d >= rs: continue
                    nx, ny = dx / d, dy / d
                    rv = (b["vx"] - a_["vx"]) * nx + (b["vy"] - a_["vy"]) * ny
                    ov = (rs - d) / 2
                    a_["x"] -= nx * ov; a_["y"] -= ny * ov; b["x"] += nx * ov; b["y"] += ny * ov
                    if rv < 0:
                        a_["vx"] += rv * nx; a_["vy"] += rv * ny; b["vx"] -= rv * nx; b["vy"] -= rv * ny
                        if a_["team"] != b["team"] and rnd.random() < conv:
                            w_ = (a_ if a_["r"] > b["r"] else b) if a_["r"] != b["r"] else (a_ if rnd.random() < .5 else b)
                            l_ = b if w_ is a_ else a_
                            l_["team"] = w_["team"]
                            if w_["r"] > 13: w_["r"] = max(13, w_["r"] - 3)
                            ev.append((t, "hit", w_["team"]))
            for b in balls:
                sp = math.hypot(b["vx"], b["vy"])
                if sp < 150: b["vx"] *= 150 / sp; b["vy"] *= 150 / sp
                if sp > 330: b["vx"] *= 330 / sp; b["vy"] *= 330 / sp
            if star:
                for b in balls:
                    if math.hypot(b["x"] - star[0], b["y"] - star[1]) < b["r"] + 22:
                        tm = b["team"]
                        for bb in balls:
                            if bb["team"] == tm: bb["r"] = 22
                        ev.append((t, "star", tm)); star = None; next_star = t + rnd.uniform(4, 7); break
        counts = [sum(1 for b in balls if b["team"] == q) for q in range(k)]
        frames.append(dict(t=t, R=R, balls=[(b["x"], b["y"], b["r"], b["team"]) for b in balls], counts=counts, star=star))
        if winner is None and max(counts) == len(balls): winner = counts.index(max(counts)); end_t = t
        if winner is not None and t > end_t + 4: break
    return frames, ev, winner, end_t

def make(seed, out):
    rnd0 = random.Random(seed)
    try:
        import json, os
        used = [m["title"] for m in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "videos.json")))]
    except Exception: used = []
    least = min(used.count(f"{t[0]} SAVAŞI") for t in THEMES)
    theme, names, pal = rnd0.choice([t for t in THEMES if used.count(f"{t[0]} SAVAŞI") == least])
    k = rnd0.choice([3, 4, 4, 5])
    shape = rnd0.choice(["circle", "circle", "square"])
    idx = rnd0.sample(range(6), k)
    teams = [(names[i], PALETTES[pal][i]) for i in idx]
    bg = rnd0.choice(BGS)
    best = None
    for tr in range(16):
        rnd = random.Random(seed * 100 + tr)
        fr, ev, w, et = simulate(rnd, k, 300, {3: .10, 4: .12, 5: .09}[k], shape)
        if w is None or not (24 < et < 50): continue
        lead = max(range(k), key=lambda q: fr[min(len(fr) - 1, int(et * 0.6 * FPS))]["counts"][q])
        best = (fr, ev, w, et)
        if lead != w: break
    if best is None: best = (fr, ev, w if w is not None else max(range(k), key=lambda q: fr[-1]["counts"][q]), et or fr[-1]["t"])
    frames, ev, winner, end_t = best
    CX, CY = W / 2, 660
    hook = rnd0.choice(["TAKIMINI SEÇ!", "RENGİNİ SEÇ!", "KİM KAZANIR?"])
    elim = {}
    for f in frames:
        for q in range(k):
            if f["counts"][q] == 0 and q not in elim: elim[q] = f["t"]
    conf = confetti(rnd0, [c for _, c in teams])
    starev = [(t, tm) for (t, kk, tm) in ev if kk == "star"]
    wr = Writer(out); au = Audio(len(frames) / FPS)
    for i, f in enumerate(frames):
        t = f["t"]; R = f["R"]
        img = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(img)
        glow = Image.new("RGB", (W, H)); g = ImageDraw.Draw(glow)
        lead = max(range(k), key=lambda q: f["counts"][q])
        rc = teams[lead][1] if t > 1 else (255, 255, 255)
        shrink = t > 24 and t < end_t
        if shrink and int(t * 4) % 2 == 0: rc = (255, 60, 60)
        box = (CX - R, CY - R, CX + R, CY + R)
        (g.ellipse if shape == "circle" else g.rectangle)(box, outline=rc, width=10)
        for (x, y, r, tm) in f["balls"]:
            if r > 13: g.ellipse((x - r - 4, y - r - 4, x + r + 4, y + r + 4), fill=teams[tm][1])
        if f["star"]:
            sx, sy = f["star"]; kk = .7 + .3 * math.sin(t * 10)
            g.ellipse((sx - 26, sy - 26, sx + 26, sy + 26), fill=scale((255, 255, 200), kk))
        img = glow_add(img, glow, 14); d = ImageDraw.Draw(img)
        (d.ellipse if shape == "circle" else d.rectangle)(box, outline=(255, 255, 255), width=4)
        if f["star"]:
            sx, sy = f["star"]
            d.polygon([(sx + (20 if q % 2 == 0 else 9) * math.cos(t * 3 + q * math.pi / 5),
                        sy + (20 if q % 2 == 0 else 9) * math.sin(t * 3 + q * math.pi / 5)) for q in range(10)], fill=(255, 250, 200))
        for (x, y, r, tm) in f["balls"]:
            d.ellipse((x - r, y - r, x + r, y + r), fill=teams[tm][1])
            d.ellipse((x - r * .45, y - r * .55, x - r * .05, y - r * .15), fill=(255, 255, 255))
        tot = sum(f["counts"]); x0 = 40; bw = W - 80
        for q in range(k):
            w_ = bw * f["counts"][q] / tot
            if w_ > 0: d.rectangle((x0, 250, x0 + w_, 290), fill=teams[q][1])
            x0 += w_
        fn = F(22 if k <= 4 else 18)
        for q in range(k):
            cx_ = W / k * (q + .5); s_ = f"{teams[q][0]} {f['counts'][q]}"
            c = teams[q][1] if f["counts"][q] else (90, 90, 90)
            tw = d.textlength(s_, font=fn); d.text((cx_ - tw / 2, 302), s_, font=fn, fill=c)
            if q in elim and t >= elim[q]: d.line((cx_ - tw / 2, 315, cx_ + tw / 2, 315), fill=(220, 220, 220), width=3)
        if t >= end_t: pass
        elif t < 3.5:
            ctext(d, 90, hook, F(64), (255, 255, 255)); ctext(d, 172, "Tahminini yorumlara yaz", F(32), (200, 200, 200))
        else:
            head = None
            for (st, tm) in starev:
                if 0 <= t - st < 1.6: head = (f"{teams[tm][0]} GÜÇLENDİ!", teams[tm][1])
            for q, et in elim.items():
                if 0 <= t - et < 1.6: head = (f"{teams[q][0]} ELENDİ!", (230, 230, 230))
            alive = [q for q in range(k) if f["counts"][q] > 0]
            if head is None and shrink and t < 26.5: head = ("ARENA DARALIYOR!", (255, 70, 70))
            if head is None and len(alive) == 2 and t < end_t: head = ("SON İKİ!", (255, 255, 255))
            if head: ctext(d, 110, head[0], F(52 if len(head[0]) < 16 else 40), head[1])
        ctext(d, 1010, "Yıldız = takım büyür, büyük top kazanır", F(24), (150, 150, 170))
        watermark(d)
        if t >= end_t:
            kk = min(1, (t - end_t) / .4)
            img = Image.blend(img, Image.new("RGB", (W, H)), .55 * kk); d = ImageDraw.Draw(img)
            draw_confetti(d, conf, t - end_t, t)
            nm = teams[winner][0]
            ctext(d, 520, nm, F(min(110, 900 // max(4, len(nm))) * (.6 + .4 * kk)), teams[winner][1])
            ctext(d, 650, "KAZANDI!", F(80), (255, 255, 255))
            if t - end_t > 1.2: ctext(d, 780, "Tahminin tuttu mu?", F(40), (220, 220, 220))
        wr.add(img)
    base = [523, 392, 659, 440, 587, 494]
    last = -1
    for (t, kk, tm) in ev:
        if kk == "hit":
            if t - last < .04: continue
            last = t; au.beep(t, base[tm])
        else: au.chord(t, base[tm])
    for q, et in elim.items(): au.drop(et)
    au.fanfare(end_t)
    wr.finish(au.a)
    return dict(kind="battle", title=f"{theme} SAVAŞI", winner=teams[winner][0],
                caption=f"{theme} SAVAŞI ⚔️ {k} takım, tek kazanan!\nTakımını seç, yoruma yaz 👇 Sonuna kadar izle, tahminin tutacak mı?",
                tags="#renksavaşı #simülasyon #kimkazanır #satisfying #keşfet #reels")
