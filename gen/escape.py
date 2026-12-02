"""Halka Kaçışı: dönen boşluklu halkalar. rings modu: iç içe halkaları kırarak kaç. split modu: kaçan her top 2'ye bölünür."""
from common import *

CX, CY = W / 2, 640

def angdiff(a, b):
    return (a - b + math.pi) % (2 * math.pi) - math.pi

def make(seed, out):
    rnd = random.Random(seed)
    mode = rnd.choice(["rings", "rings", "split"])
    pal = PALETTES[rnd.choice(list(PALETTES))]
    bg = rnd.choice(BGS)
    G = rnd.uniform(500, 800)
    MINSP = rnd.uniform(520, 650)
    success = False
    wr = None
    if mode == "rings":
        n = rnd.randint(6, 11)
        rings = []
        for i in range(n):
            rr = 70 + i * (250 / max(1, n - 1))
            rings.append(dict(R=rr, gap=rnd.uniform(.5, .75) - i * .015, ang=rnd.uniform(0, 6.28),
                              w=rnd.choice([-1, 1]) * rnd.uniform(.8, 2.2), alive=True, col=pal[i % len(pal)], broke=None))
        nb = rnd.choice([1, 1, 2])
        balls = [dict(x=CX + (i * 20 - 10 * (nb - 1)), y=CY, vx=rnd.uniform(-150, 150), vy=rnd.uniform(-200, 0), r=10,
                      col=[(255, 255, 255), (255, 230, 90)][i], escaped=False) for i in range(nb)]
        hook = rnd.choice(["Bu top kaçabilecek mi?", f"{n} halkayı kırabilir mi?", "Kaç saniyede kaçar?"])
        if nb == 2: hook = "Beyaz mı sarı mı önce kaçar?"
    else:
        rings = [dict(R=280, gap=rnd.uniform(.45, .7), ang=0, w=rnd.choice([-1, 1]) * rnd.uniform(.9, 1.6), alive=True, col=rnd.choice(pal), broke=None)]
        balls = [dict(x=CX, y=CY - 100, vx=rnd.uniform(-150, 150), vy=0, r=12, col=rnd.choice(pal), escaped=False)]
        hook = rnd.choice(["Kaçan her top 2'ye bölünür", "Her kaçış = 2 yeni top"])
        target = rnd.choice([100, 150, 200])
    parts = []  # particles
    fallen = []
    events = []
    dur_max = 46; end_t = None; escaped_count = 0
    SUB = 4; dt = 1 / FPS / SUB
    frames_img = []
    wr = Writer(out); au = Audio(dur_max + 6)
    conf = confetti(rnd, pal)
    for fr in range(int((dur_max + 5) * FPS)):
        t = fr / FPS
        if end_t is None:
            for s in range(SUB):
                for rg in rings: rg["ang"] += rg["w"] * dt
                newb = []
                for b in balls:
                    if b["escaped"]: continue
                    b["vy"] += G * dt; b["x"] += b["vx"] * dt; b["y"] += b["vy"] * dt
                    dx, dy = b["x"] - CX, b["y"] - CY; d = math.hypot(dx, dy) or 1e-6
                    ang = math.atan2(dy, dx)
                    for ri, rg in enumerate(rings):
                        if not rg["alive"]: continue
                        R = rg["R"]
                        ingap = abs(angdiff(ang, rg["ang"])) < rg["gap"] / 2
                        if abs(d - R) < b["r"] + 3 and not ingap:
                            nx, ny = dx / d, dy / d
                            side = 1 if d < R else -1
                            vn = (b["vx"] * nx + b["vy"] * ny) * side
                            if vn > 0:
                                b["vx"] -= 2 * vn * nx * side; b["vy"] -= 2 * vn * ny * side
                                b["vx"] *= 1.01; b["vy"] *= 1.01
                                tx, ty = -ny, nx; b["vx"] += tx * rg["w"] * R * .05; b["vy"] += ty * rg["w"] * R * .05
                                sp2 = math.hypot(b["vx"], b["vy"])
                                if sp2 < MINSP: b["vx"] *= MINSP / sp2; b["vy"] *= MINSP / sp2
                                events.append((t, "bounce", ri))
                            b["x"] = CX + nx * (R - side * (b["r"] + 3)); b["y"] = CY + ny * (R - side * (b["r"] + 3))
                        elif d > R + b["r"] + 4 and mode == "rings" and all(not r2["alive"] or r2["R"] >= R for r2 in rings if r2 is not rg) and rg["alive"]:
                            pass
                    sp = math.hypot(b["vx"], b["vy"])
                    if sp > 900: b["vx"] *= 900 / sp; b["vy"] *= 900 / sp
                    if mode == "rings":
                        for ri, rg in enumerate(rings):
                            if rg["alive"] and d > rg["R"] + b["r"] + 2 and all((not r2["alive"]) or r2["R"] > rg["R"] or r2 is rg for r2 in rings):
                                rg["alive"] = False; rg["broke"] = t; events.append((t, "break", ri))
                                for q in range(40):
                                    a = rnd.uniform(0, 6.28)
                                    parts.append([CX + rg["R"] * math.cos(a), CY + rg["R"] * math.sin(a), math.cos(a) * rnd.uniform(50, 250),
                                                  math.sin(a) * rnd.uniform(50, 250) - 100, rg["col"], t])
                        if all(not rg["alive"] for rg in rings) and end_t is None:
                            end_t = t; success = True; events.append((t, "win", 0))
                    else:
                        rg = rings[0]
                        if d > rg["R"] + b["r"] + 2:
                            b["escaped"] = True; escaped_count += 1; fallen.append([b["x"], b["y"], b["vx"], b["vy"], b["col"], b["r"]])
                            events.append((t, "esc", escaped_count))
                            for q in range(2):
                                if len(balls) + len(newb) < 400:
                                    newb.append(dict(x=CX + rnd.uniform(-30, 30), y=CY - 60, vx=rnd.uniform(-250, 250), vy=rnd.uniform(-250, 0),
                                                     r=b["r"], col=rnd.choice(pal), escaped=False))
                            if escaped_count >= target and end_t is None: end_t = t; events.append((t, "win", 0))
                balls = [b for b in balls if not b["escaped"]] + newb
                if mode == "split" and len(balls) > 1:
                    for i in range(len(balls)):
                        a_ = balls[i]
                        for j in range(i + 1, min(len(balls), i + 40)):
                            b = balls[j]; dx, dy = b["x"] - a_["x"], b["y"] - a_["y"]; rs = a_["r"] + b["r"]
                            if abs(dx) < rs and abs(dy) < rs:
                                dd = math.hypot(dx, dy)
                                if 0 < dd < rs:
                                    nx, ny = dx / dd, dy / dd; ov = (rs - dd) / 2
                                    a_["x"] -= nx * ov; a_["y"] -= ny * ov; b["x"] += nx * ov; b["y"] += ny * ov
                                    rv = (b["vx"] - a_["vx"]) * nx + (b["vy"] - a_["vy"]) * ny
                                    if rv < 0: a_["vx"] += rv * nx; a_["vy"] += rv * ny; b["vx"] -= rv * nx; b["vy"] -= rv * ny
                if t >= dur_max and end_t is None: end_t = t; success = mode == "split"; events.append((t, "win" if success else "fail", 0))
        else:
            if t > end_t + 4.5: break
        for f_ in fallen: f_[3] += G / FPS; f_[0] += f_[2] / FPS; f_[1] += f_[3] / FPS
        fallen = [f_ for f_ in fallen if f_[1] < H + 50]
        for p in parts: p[3] += 400 / FPS; p[0] += p[2] / FPS; p[1] += p[3] / FPS
        parts = [p for p in parts if t - p[5] < 1.5]
        img = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(img)
        glow = Image.new("RGB", (W, H)); g = ImageDraw.Draw(glow)
        for rg in rings:
            if not rg["alive"]: continue
            R = rg["R"]; a0 = math.degrees(rg["ang"] + rg["gap"] / 2); a1 = math.degrees(rg["ang"] - rg["gap"] / 2) + 360
            g.arc((CX - R, CY - R, CX + R, CY + R), a0, a1, fill=rg["col"], width=8)
        for b in balls: g.ellipse((b["x"] - b["r"] - 3, b["y"] - b["r"] - 3, b["x"] + b["r"] + 3, b["y"] + b["r"] + 3), fill=b["col"])
        img = glow_add(img, glow, 10); d = ImageDraw.Draw(img)
        for b in balls: d.ellipse((b["x"] - b["r"], b["y"] - b["r"], b["x"] + b["r"], b["y"] + b["r"]), fill=b["col"])
        for f_ in fallen: d.ellipse((f_[0] - f_[5], f_[1] - f_[5], f_[0] + f_[5], f_[1] + f_[5]), fill=scale(f_[4], .6))
        for p in parts:
            k = 1 - (t - p[5]) / 1.5; d.rectangle((p[0] - 3, p[1] - 3, p[0] + 3, p[1] + 3), fill=scale(p[4], k))
        if mode == "rings":
            left = sum(1 for rg in rings if rg["alive"])
            ctext(d, 970, f"Kalan halka: {left}", F(40), (230, 230, 230))
        else:
            ctext(d, 960, f"Kaçan: {escaped_count} / {target}", F(40), (230, 230, 230))
            ctext(d, 1015, f"İçerideki top: {len(balls)}", F(30), (170, 170, 180))
        tt = min(t, end_t) if end_t else t
        ctext(d, 260, f"{tt:05.2f} sn", F(34), (160, 160, 175))
        if t < 3.5: ctext(d, 120, hook, F(48 if len(hook) < 22 else 38), (255, 255, 255))
        watermark(d)
        if end_t and t >= end_t:
            k = min(1, (t - end_t) / .4)
            img = Image.blend(img, Image.new("RGB", (W, H)), .5 * k); d = ImageDraw.Draw(img)
            draw_confetti(d, conf, t - end_t, t)
            if mode == "rings" and not success:
                ctext(d, 520, "KAÇAMADI!", F(100 * (.6 + .4 * k)), (255, 80, 80))
                ctext(d, 660, f"{sum(1 for rg in rings if rg['alive'])} halka kaldı", F(52), pal[0])
                if t - end_t > 1.2: ctext(d, 760, "Sen kaç halka tahmin etmiştin?", F(34), (220, 220, 220))
            elif mode == "rings":
                ctext(d, 520, "KAÇTI!", F(110 * (.6 + .4 * k)), (255, 255, 255))
                ctext(d, 660, f"{end_t:.2f} saniye", F(56), pal[0])
                if t - end_t > 1.2: ctext(d, 760, "Tahminine yakın mıydı?", F(38), (220, 220, 220))
            else:
                ctext(d, 520, f"{escaped_count} KAÇIŞ!", F(90 * (.6 + .4 * k)), (255, 255, 255))
                ctext(d, 650, f"İçeride {len(balls)} top kaldı", F(44), pal[1])
        wr.add(img)
    last = -1
    for (t, kind, v) in events:
        if kind == "bounce":
            if t - last < .03: continue
            last = t; au.beep(t, 300 + 60 * v if mode == "rings" else 440)
        elif kind == "break": au.crack(t); au.chord(t, 330 + 40 * v)
        elif kind == "esc": au.beep(t, 600 + min(800, v * 4), .1, .15)
        elif kind == "win": au.fanfare(t)
        elif kind == "fail": au.drop(t); au.drop(t + .3)
    wr.finish(au.a)
    if mode == "rings":
        return dict(kind="rings", title="HALKA KAÇIŞI", caption=f"{len(rings)} dönen halka, tek top 🌀\nSence kaç saniyede kaçar? Tahminini yaz 👇",
                    tags="#simülasyon #fizik #satisfying #oddlysatisfying #keşfet #reels")
    return dict(kind="split", title="BÖLÜNEN TOPLAR", caption=f"Kaçan her top ikiye bölünüyor 🤯\nSonunda içeride kaç top kalır? Tahminini yaz 👇",
                tags="#simülasyon #fizik #satisfying #kaos #keşfet #reels")
