"""Toplu üretim: python3 batch.py ADET [BAŞLANGIÇ_SEED]
Videoları ../videos/ altına yazar, ../videos.json manifestine ekler, her 6 videoda bir GitHub'a push eder.
Türler sırayla döner; seed'ler manifestte tutulur, aynı (tür, seed) asla tekrar üretilmez."""
import sys, os, json, subprocess, importlib, random, time
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAN = os.path.join(ROOT, "videos.json")
ORDER = ["territory", "grow", "escape", "bricks", "race", "survival", "battle", "grow", "bricks", "escape", "territory", "race", "grow", "survival"]

def load():
    return json.load(open(MAN)) if os.path.exists(MAN) else []

FONTS = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf",
         "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf", "/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf",
         "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"]

def job(args):
    kind, seed, path = args
    import common
    fonts = [f for f in FONTS if os.path.exists(f)]
    common.FB = random.Random(seed).choice(fonts); common._fc.clear()
    m = importlib.import_module(kind).make(seed, path)
    import captions
    m["caption"] = captions.pick(m.get("kind", kind), seed, m["caption"])
    m["seed"] = seed; m["gen"] = kind; m["file"] = "videos/" + os.path.basename(path)
    return m

def push(msg):
    subprocess.run(["git", "-C", ROOT, "add", "-A"], check=True)
    r = subprocess.run(["git", "-C", ROOT, "-c", "user.name=Claude", "-c", "user.email=noreply@anthropic.com", "commit", "-qm",
                        msg + "\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"])
    if r.returncode == 0:
        for _ in range(3):
            if subprocess.run(["git", "-C", ROOT, "-c", "push.negotiate=true", "push", "-q", "origin", "main"]).returncode == 0: break
            time.sleep(5)

def main():
    count = int(sys.argv[1]); deadline = float(sys.argv[2]) if len(sys.argv) > 2 else 1e18
    man = load(); used = {(m["gen"], m["seed"]) for m in man}
    os.makedirs(os.path.join(ROOT, "videos"), exist_ok=True)
    nxt = len(man) + 1; rnd = random.Random(time.time())
    todo = []
    wpath = os.path.join(ROOT, "weights.json")
    weights = json.load(open(wpath)) if os.path.exists(wpath) else {}
    pool = []
    for k in set(ORDER):
        if k.startswith("_"): continue
        pool += [k] * max(1, int(round(weights.get(k, 1.0) * 4)))
    last = None
    for q in range(count):
        if weights:
            kind = rnd.choice([k for k in pool if k != last] or pool)
        else:
            kind = ORDER[(len(man) + q) % len(ORDER)]
        last = kind
        while True:
            seed = rnd.randint(1000, 999999)
            if (kind, seed) not in used: used.add((kind, seed)); break
        todo.append((kind, seed, os.path.join(ROOT, "videos", f"{nxt + q:03d}_{kind}.mp4")))
    done = 0
    with ProcessPoolExecutor(2) as ex:
        for i in range(0, len(todo), 2):
            if time.time() > deadline: break
            for m in ex.map(job, todo[i:i + 2]):
                m["posted"] = False; man.append(m); done += 1
                json.dump(man, open(MAN, "w"), ensure_ascii=False, indent=1)
                print(m["file"], m["title"], flush=True)
            if done % 6 == 0: push(f"Add videos (total {len(man)})")
    push(f"Add videos (total {len(man)})")

if __name__ == "__main__":
    main()
