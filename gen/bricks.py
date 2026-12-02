"""Tuğla Kırıcı: numaralı tuğlalar, toplar kendiliğinden kırar; '+1' halkaları yeni top verir. Süre dolmadan temizlenir mi?"""
from common import *

def make(seed, out):
    rnd = random.Random(seed)
    pal = PALETTES[rnd.choice(list(PALETTES))]; bg = rnd.choice(BGS)
    cols, rows = rnd.choice([(7, 8), (8, 9), (6, 7)])
    X0, X1, Y0, Y1 = 30, 690, 300, 1150
    bw = (X1 - X0) / cols; bh = 46; top = 340
    maxhp = rnd.choice([6, 9, 12])
    bricks = []
    pattern = rnd.choice(["pyramid", "random", "heart", "stripes"])
    for y in range(rows):
        for x in range(cols):
            on = True
            if pattern == "pyramid": on = abs(x - (cols - 1) / 2) <= y / 1.4 + .5
            elif pattern == "random": on = rnd.random() < .75
            elif pattern == "heart":
                u = (x - (cols - 1) / 2) / (cols / 2.2); v = 1.1 - y / (rows / 2.3)
                on = (u * u + v * v - 1) ** 3 - u * u * v ** 3 <= 0
            elif pattern == "stripes": on = y % 2 == 0 or x % 3 == 0
            if on: bricks.append(dict(x=X0 + x * bw, y=top + y * bh, hp=rnd.randint(1, maxhp), flash=-9))
    plus = [dict(x=rnd.uniform(X0 + 40, X1 - 40), y=rnd.uniform(top + rows * bh + 40, 980), taken=False) for _ in range(rnd.randint(3, 6))]
    balls = [dict(x=W / 2, y=1100, vx=rnd.uniform(-200, 200), vy=-520)]
    total0 = sum(b["hp"] for b in bricks)
    dur = rnd.choice([40, 45, 50]); end_t = None; win = False; fan = False
    hook = rnd.choice(["Süre bitmeden temizler mi?", f"{dur} saniyede bitebilir mi?", "Hepsini kırabilir mi?"])
    wr = Writer(out); au = Audio(dur + 6); SUB = 4; dt = 1 / FPS / SUB; r = 9; last = -1
    conf = confetti(rnd, pal); parts = []
    for fr in range(int((dur + 5) * FPS)):
        t = fr / FPS
        if end_t is None:
            for s in range(SUB):
                tt = t + s * dt
                for b in balls:
                    b["x"] += b["vx"] * dt; b["y"] += b["vy"] * dt
                    if b["x"] < X0 + r: b["x"] = X0 + r; b["vx"] = abs(b["vx"])
                    if b["x"] > X1 - r: b["x"] = X1 - r; b["vx"] = -abs(b["vx"])
                    if b["y"] < Y0 + r: b["y"] = Y0 + r; b["vy"] = abs(b["vy"])
                    if b["y"] > Y1 - r: b["y"] = Y1 - r; b["vy"] = -abs(b["vy"]); b["vx"] += rnd.uniform(-40, 40)
                    for br in bricks:
                        if br["hp"] <= 0: continue
                        if br["x"] - r < b["x"] < br["x"] + bw + r and br["y"] - r < b["y"] < br["y"] + bh + r:
                            ox = min(b["x"] - (br["x"] - r), br["x"] + bw + r - b["x"]); oy = min(b["y"] - (br["y"] - r), br["y"] + bh + r - b["y"])
                            if ox < oy:
                                b["vx"] = -b["vx"]; b["x"] += -ox if b["x"] < br["x"] + bw / 2 else ox
                            else:
                                b["vy"] = -b["vy"]; b["y"] += -oy if b["y"] < br["y"] + bh / 2 else oy
                            br["hp"] -= 1; br["flash"] = tt
                            if tt - last > .03: au.beep(tt, 300 + 40 * min(20, br["hp"]), .06, .14, 60); last = tt
                            if br["hp"] == 0:
                                au.crack(tt, .18)
                                for q in range(14): parts.append([br["x"] + bw / 2, br["y"] + bh / 2, rnd.uniform(-250, 250), rnd.uniform(-250, 150), pal[q % len(pal)], tt])
                            break
                    for p in plus:
                        if not p["taken"] and math.hypot(b["x"] - p["x"], b["y"] - p["y"]) < 26:
                            p["taken"] = tt; au.chord(tt, 660)
                            for q in range(2):
                                a = rnd.uniform(-2.6, -.5); balls.append(dict(x=p["x"], y=p["y"], vx=560 * math.cos(a), vy=560 * math.sin(a)))
                            break
                for b in balls:
                    sp = math.hypot(b["vx"], b["vy"]) or 1
                    b["vx"] *= 560 / sp; b["vy"] *= 560 / sp
                    if abs(b["vy"]) < 120: b["vy"] = math.copysign(120, b["vy"] or 1)
            if all(br["hp"] <= 0 for br in bricks): end_t = t; win = True
            elif t >= dur: end_t = t
            if t > 8 and fr % (FPS * 6) == 0 and len(balls) < 12:
                balls.append(dict(x=W / 2, y=1100, vx=rnd.uniform(-200, 200), vy=-520))
        for p in parts: p[3] += 600 / FPS; p[0] += p[2] / FPS; p[1] += p[3] / FPS
        parts = [p for p in parts if t - p[5] < 1.2]
        img = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(img)
        d.rectangle((X0 - 3, Y0 - 3, X1 + 3, Y1 + 3), outline=(90, 90, 110), width=3)
        fn = F(22)
        for br in bricks:
            if br["hp"] <= 0: continue
            c = pal[min(len(pal) - 1, (br["hp"] - 1) * len(pal) // maxhp)]
            if t - br["flash"] < .08: c = (255, 255, 255)
            d.rounded_rectangle((br["x"] + 3, br["y"] + 3, br["x"] + bw - 3, br["y"] + bh - 3), radius=8, fill=c)
            s_ = str(br["hp"]); tw = d.textlength(s_, font=fn)
            d.text((br["x"] + bw / 2 - tw / 2, br["y"] + bh / 2 - 13), s_, font=fn, fill=(20, 20, 25))
        for p in plus:
            if not p["taken"]:
                rr = 20 + 3 * math.sin(t * 6); d.ellipse((p["x"] - rr, p["y"] - rr, p["x"] + rr, p["y"] + rr), outline=(255, 255, 255), width=3)
                ctext(d, p["y"] - 13, "+2", F(20), (255, 255, 255), x=p["x"])
        for p in parts:
            k = 1 - (t - p[5]) / 1.2; d.rectangle((p[0] - 4, p[1] - 4, p[0] + 4, p[1] + 4), fill=scale(p[4], k))
        for b in balls: d.ellipse((b["x"] - r, b["y"] - r, b["x"] + r, b["y"] + r), fill=(255, 255, 255))
        rem = max(0, dur - min(t, end_t or t)); left = sum(max(0, br["hp"]) for br in bricks)
        ctext(d, 200, f"{rem:04.1f} sn", F(46), (255, 255, 255) if rem > 5 else (255, 80, 80))
        ctext(d, 255, f"Kalan vuruş: {left}   Top: {len(balls)}", F(26), (180, 180, 195))
        if t < 3.5: ctext(d, 120, hook, F(46 if len(hook) < 24 else 38), (255, 255, 255))
        watermark(d)
        if end_t is not None and t >= end_t:
            if not fan: (au.fanfare if win else au.drop)(end_t); fan = True
            k = min(1, (t - end_t) / .4)
            img = Image.blend(img, Image.new("RGB", (W, H)), .55 * k); d = ImageDraw.Draw(img)
            if win:
                draw_confetti(d, conf, t - end_t, t)
                ctext(d, 520, "TEMİZLENDİ!", F(90 * (.6 + .4 * k)), (255, 255, 255)); ctext(d, 650, f"{end_t:.1f} saniyede", F(56), pal[0])
            else:
                ctext(d, 520, "SÜRE BİTTİ!", F(90 * (.6 + .4 * k)), (255, 80, 80)); ctext(d, 650, f"{left} vuruş kaldı", F(56), pal[1])
            if t - end_t > 1.2: ctext(d, 770, "Tahminin tuttu mu?", F(40), (220, 220, 220))
            if t > end_t + 4: break
        wr.add(img)
    wr.finish(au.a)
    return dict(kind="bricks", title="TUĞLA KIRICI", caption=f"{len(bricks)} tuğla, {dur} saniye ⏱️\nToplar kendi kendine kırıyor. Süre yetecek mi? Tahminin? 👇",
                tags="#tuğlakırıcı #oddlysatisfying #oyun #simülasyon #keşfet #reels")
