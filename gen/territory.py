"""Bölge Savaşı: her takımın topu rakip bölgedeki kareleri kendi rengine boyar. Izgara ele geçirme."""
from common import *

SETS = [("GÜNDÜZ", (250, 240, 220), "GECE", (30, 34, 60)), ("ATEŞ", (255, 110, 50), "BUZ", (90, 200, 255)),
        ("PEMBE", (255, 120, 180), "MAVİ", (70, 120, 255)), ("YEŞİL", (90, 220, 120), "MOR", (150, 90, 230)),
        ("ALTIN", (255, 200, 60), "GÜMÜŞ", (180, 190, 205)), ("KİRAZ", (220, 40, 70), "NANE", (120, 240, 200))]

def make(seed, out):
    rnd = random.Random(seed)
    four = rnd.random() < .35
    if four:
        teams = [("KIRMIZI", (240, 70, 80)), ("MAVİ", (70, 140, 255)), ("YEŞİL", (80, 215, 120)), ("SARI", (250, 210, 60))]
    else:
        a = rnd.choice(SETS); teams = [(a[0], a[1]), (a[2], a[3])]
    k = len(teams)
    N = rnd.choice([20, 24, 30]); S = 640 / N; X0, Y0 = 40, 340
    grid = [[0] * N for _ in range(N)]
    for y in range(N):
        for x in range(N):
            grid[y][x] = (x >= N // 2) * 1 if k == 2 else (x >= N // 2) + 2 * (y >= N // 2)
    nb = rnd.choice([1, 1, 2, 3])
    balls = []
    for t in range(k):
        for q in range(nb):
            cx = (N // 4 + (t % 2) * N // 2) * S + X0; cy = (N // 4 + (t // 2) * N // 2 if k == 4 else N // 2 + q * 3 - 3) * S + Y0
            a = rnd.uniform(0, 6.28); sp = rnd.uniform(380, 460)
            balls.append(dict(x=cx + rnd.uniform(-20, 20), y=cy + rnd.uniform(-20, 20), vx=sp * math.cos(a), vy=sp * math.sin(a), t=t))
    r = S * .45
    dur = rnd.choice([30, 35, 40]); hook = rnd.choice(["Hangi taraf kazanır?", "Bölgeni seç!", "Sonunda kim daha çok?"])
    wr = Writer(out); au = Audio(dur + 5); SUB = 4; dt = 1 / FPS / SUB
    hist = []; conf = confetti(rnd, [c for _, c in teams]); bg = (8, 8, 12)
    tfont = F(30)
    boost_t = dur * rnd.uniform(.45, .6); boost_team = None
    for fr in range(int((dur + 4) * FPS)):
        t = fr / FPS
        if boost_team is None and t >= boost_t:
            cnt0 = [sum(row.count(q) for row in grid) for q in range(k)]
            boost_team = min(range(k), key=lambda q: cnt0[q])
            src = next(b for b in balls if b["t"] == boost_team)
            for q in range(2):
                a = rnd.uniform(0, 6.28); balls.append(dict(x=src["x"], y=src["y"], vx=420 * math.cos(a), vy=420 * math.sin(a), t=boost_team))
            au.chord(t, 523)
        if t < dur:
            for s in range(SUB):
                for b in balls:
                    b["x"] += b["vx"] * dt; b["y"] += b["vy"] * dt
                    if b["x"] < X0 + r: b["x"] = X0 + r; b["vx"] = abs(b["vx"])
                    if b["x"] > X0 + 640 - r: b["x"] = X0 + 640 - r; b["vx"] = -abs(b["vx"])
                    if b["y"] < Y0 + r: b["y"] = Y0 + r; b["vy"] = abs(b["vy"])
                    if b["y"] > Y0 + 640 - r: b["y"] = Y0 + 640 - r; b["vy"] = -abs(b["vy"])
                    for (ox, oy) in ((r, 0), (-r, 0), (0, r), (0, -r)):
                        gx = int((b["x"] + ox - X0) // S); gy = int((b["y"] + oy - Y0) // S)
                        if 0 <= gx < N and 0 <= gy < N and grid[gy][gx] != b["t"]:
                            grid[gy][gx] = b["t"]
                            if ox: b["vx"] = -b["vx"]
                            else: b["vy"] = -b["vy"]
                            b["vx"] += rnd.uniform(-8, 8); au.beep(t + s * dt, 300 + 120 * b["t"] + rnd.uniform(0, 40), .05, .06, 70)
                            break
        cnt = [sum(row.count(q) for row in grid) for q in range(k)]
        img = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(img)
        for y in range(N):
            for x in range(N):
                c = teams[grid[y][x]][1]
                d.rectangle((X0 + x * S, Y0 + y * S, X0 + (x + 1) * S - 1, Y0 + (y + 1) * S - 1), fill=c)
        for b in balls:
            opp = teams[(b["t"] + 1) % k][1] if k == 2 else (20, 20, 20)
            col = teams[b["t"]][1]
            d.ellipse((b["x"] - r - 2, b["y"] - r - 2, b["x"] + r + 2, b["y"] + r + 2), fill=(20, 20, 25) if sum(col) > 400 else (245, 245, 245))
            d.ellipse((b["x"] - r, b["y"] - r, b["x"] + r, b["y"] + r), fill=col)
        tot = N * N; x0 = 40
        for q in range(k):
            w_ = 640 * cnt[q] / tot; d.rectangle((x0, 1010, x0 + w_, 1050), fill=teams[q][1]); x0 += w_
        for q in range(k):
            s_ = f"{teams[q][0]} %{100 * cnt[q] / tot:.0f}"
            ctext(d, 1065 + (q // 2) * 40, s_, tfont, teams[q][1] if sum(teams[q][1]) > 150 else (200, 200, 220), x=W / 4 + (q % 2) * W / 2)
        rem = max(0, dur - t)
        ctext(d, 260, f"{rem:04.1f}", F(48), (255, 255, 255) if rem > 5 else (255, 80, 80))
        if t < 3.5: ctext(d, 150, hook, F(54), (255, 255, 255))
        elif boost_team is not None and 0 <= t - boost_t < 2: ctext(d, 150, f"{teams[boost_team][0]} +2 TOP!", F(54), teams[boost_team][1])
        elif rem <= 5 and rem > 0: ctext(d, 150, "SON 5 SANİYE!", F(50), (255, 80, 80))
        watermark(d)
        if t >= dur:
            if fr == int(dur * FPS): au.fanfare(t)
            win = max(range(k), key=lambda q: cnt[q])
            kk = min(1, (t - dur) / .4)
            img = Image.blend(img, Image.new("RGB", (W, H)), .6 * kk); d = ImageDraw.Draw(img)
            draw_confetti(d, conf, t - dur, t)
            ctext(d, 520, teams[win][0], F(110 * (.6 + .4 * kk)), teams[win][1] if sum(teams[win][1]) > 150 else (200, 200, 230))
            ctext(d, 660, f"KAZANDI! %{100 * cnt[win] / tot:.0f}", F(64), (255, 255, 255))
            if t - dur > 1.2: ctext(d, 770, "Tahminin tuttu mu?", F(40), (220, 220, 220))
        if 0 < rem < 5 and fr % FPS == 0: au.tick(t)
        wr.add(img)
    wr.finish(au.a)
    nm = " vs ".join(n for n, _ in teams)
    return dict(kind="territory", title="BÖLGE SAVAŞI", caption=f"{nm} 🟥🟦\nToplar rakip bölgeyi kendi rengine boyuyor. Süre bitince kim önde olur? 👇",
                tags="#bölgesavaşı #simülasyon #oddlysatisfying #kimkazanır #keşfet #reels")
