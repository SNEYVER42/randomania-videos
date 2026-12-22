"""Randomania (IG/TT/YT): Buffer <-> randomania.csv esitle, bos yerleri sıradaki videolarla doldur.
- Buffer'da gonderilmis planlilar -> "paylaşıldı <gün ay>"
- Kanal basina en fazla 10 planli (ucretsiz plan). Uc kanal ayni gun ayni saatte, gunde 1 video, 20:00-22:00.
- Sira: RASTGELE (yeni eklenenler sona birakilmaz); o gun doluysa sonraki bos gune kayar.
- TEKRAR YOK: buffer_gonderilen.txt'deki ya da durumu "sırada" olmayan hicbir video tekrar planlanmaz.
MODE=dry: yapacagini yazar. MODE=live: planlar ve CSV'leri yazar."""
import csv, io, json, os, random, re, sys, urllib.request
from datetime import datetime, timedelta, timezone
TR = timezone(timedelta(hours=3)); MODE = os.environ.get("MODE", "dry")
TOKEN = os.environ["BUFFER_TOKEN_RANDOMANIA"]; API = "https://api.buffer.com"
ORG = "6b1081fa5f2dd000780bab7c"
IG, TT, YT = "6b1082e68541f09ecb22fd00", "6b11120a8541f09ecb2b7ed0", "6b11125b8541f09ecb2b80d3"
AY = ["Oca","Şub","Mar","Nis","May","Haz","Tem","Ağu","Eyl","Eki","Kas","Ara"]
RAW = "https://raw.githubusercontent.com/SNEYVER42/randomania-videos/main/final/"
CSV, LOG = "paylasim/randomania.csv", "paylasim/buffer_gonderilen.txt"

def gql(q, v=None):
    r = urllib.request.Request(API, json.dumps({"query": q, "variables": v or {}}).encode(),
        {"Authorization": "Bearer " + TOKEN, "Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(r, timeout=60))
    if d.get("errors"): sys.exit("GQL HATA: " + json.dumps(d["errors"], ensure_ascii=False)[:1500])
    return d["data"]

def posts(ch):
    out, after = [], None
    while True:
        d = gql('query($o:OrganizationId!,$c:[ChannelId!],$a:String){posts(input:{organizationId:$o,filter:{channelIds:$c,status:[scheduled,sent,error]},sort:[{field:dueAt,direction:asc}]},first:100,after:$a){edges{node{id status dueAt}}pageInfo{endCursor hasNextPage}}}',
                {"o": ORG, "c": [ch], "a": after})["posts"]
        out += [e["node"] for e in d["edges"]]
        if not d["pageInfo"]["hasNextPage"]: return out
        after = d["pageInfo"]["endCursor"]

def tr(s): return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(TR)
def parse(g, a, hm, now):  # "24","Ara","20:45" -> datetime (yil donumu dahil)
    mo = AY.index(a) + 1; yr = now.year + (1 if mo < now.month - 6 else 0) - (1 if mo > now.month + 6 else 0)
    h, m = map(int, hm.split(":")); return datetime(yr, mo, int(g), h, m, tzinfo=TR)

now = datetime.now(TR)
assert parse("2", "Oca", "20:10", datetime(2026, 12, 20, tzinfo=TR)).year == 2027
rows = list(csv.reader(open(CSV, encoding="utf-8-sig").read().splitlines())); hdr, body = rows[0], rows[1:]
log = set(open(LOG, encoding="utf-8").read().split()) if os.path.exists(LOG) else set()
SAAT = json.load(open("paylasim/saatler_randomania.json")) if os.path.exists("paylasim/saatler_randomania.json") else {}
ab = {r[0]: (r[2], r[3]) for r in csv.reader(open("paylasim/ab_secenekleri.csv", encoding="utf-8-sig")) if len(r) >= 4}

P = {ch: posts(ch) for ch in (IG, TT, YT)}
hata = [p["id"] for ps in P.values() for p in ps if p["status"] == "error"]
ig_by = {tr(p["dueAt"]).strftime("%Y-%m-%d %H:%M"): p["status"] for p in P[IG] if p["dueAt"]}
sent_n = 0
for r in body:
    m = re.match(r"(\d+) (\w+) (\d\d:\d\d) planlı", r[3])
    if m and ig_by.get(parse(m[1], m[2], m[3], now).strftime("%Y-%m-%d %H:%M")) == "sent":
        r[3] = f"paylaşıldı {m[1]} {m[2]}"; sent_n += 1
    if not r[3].startswith("sırada"): log.add(r[1])  # planli/paylasilmis her video kalici kayda

sched = [tr(p["dueAt"]) for ps in P.values() for p in ps if p["status"] == "scheduled" and p["dueAt"]]
need = 10 - max(sum(p["status"] == "scheduled" for p in ps) for ps in P.values())
busy = {d.date() for d in sched}
def when(r):
    m = re.search(r"(\d+) (\w+) (\d\d:\d\d)", r[3]); return parse(m[1], m[2], m[3], now) if m else now + timedelta(days=400)
stock = [r for r in body if r[3].startswith("sırada") and r[1] not in log]
random.shuffle(stock)  # KURAL: rastgele sira; yeni videolar sona birakilmaz

def caption(r):
    t = r[2]; a, b = ab.get(r[1], (None, None))
    if a: return (f"{t} 👀 Ne yaparsın?\n🅰️ {a}\n🅱️ {b}\n👇 Yorumlara yaz, 2. bölüm sizin seçiminizle!\n\n🤖 Bu video yapay zekâ ile üretildi.\n#yapayzeka #gizem #randomania",
                  f"{t}: A mı B mi? #shorts")
    return (f"{t} 👀 Bunu biliyor muydun? Yorumlara yaz! 👇\n\n🤖 Bu video yapay zekâ ile üretildi.\n#yapayzeka #gizem #randomania", f"{t} #shorts")

new = 0
for r in stock:
    if need <= 0: break
    due = now.replace(hour=20, minute=0, second=0, microsecond=0)  # en yakin bos gunden basla; eski 'sırada · tarih' yok sayilir
    if SAAT.get("hazir") and random.random() < 0.8:  # %80 en iyi dilim, %20 deneme
        h, m = map(int, random.choice(SAAT["en_iyi"]).split(":")); due = due.replace(hour=h, minute=m + random.choice(range(0, 30, 5)))
    elif not 20 <= due.hour < 22: due = due.replace(hour=20 + random.randint(0, 1), minute=random.choice(range(0, 60, 5)))
    while due.date() in busy or due <= now + timedelta(minutes=30): due += timedelta(days=1)
    text, title = caption(r)
    print(f"[{MODE}] {r[1]} -> {due:%Y-%m-%d %H:%M}")
    if MODE == "live":
        base = {"schedulingType": "automatic", "mode": "customScheduled", "dueAt": due.isoformat(), "text": text, "assets": [{"video": {"url": RAW + r[1]}}]}
        for ch, meta in ((IG, {"instagram": {"type": "reel", "shouldShareToFeed": True, "isAiGenerated": True}}),
                         (TT, {"tiktok": {"isAiGenerated": True}}),
                         (YT, {"youtube": {"type": "short", "title": title[:100], "categoryId": "24", "isAiGenerated": True}})):
            res = gql('mutation($i:CreatePostInput!){createPost(input:$i){__typename ... on MutationError{message}}}', {"i": {**base, "channelId": ch, "metadata": meta}})
            if res["createPost"]["__typename"] != "PostActionSuccess": sys.exit(f"Buffer reddetti ({r[1]}): {res}")
        r[3] = f"{due.day} {AY[due.month-1]} {due:%H:%M} planlı"; log.add(r[1])
    busy.add(due.date()); need -= 1; new += 1

if MODE == "live" or sent_n:
    b = io.StringIO(); w = csv.writer(b, lineterminator="\n"); w.writerow(hdr); w.writerows(body)
    open(CSV, "w", encoding="utf-8").write(b.getvalue())
    open(LOG, "w", encoding="utf-8").write("\n".join(sorted(log)) + "\n")
print(f"yeni={new} paylasildi={sent_n} bos_yer_kaldi={max(need,0)} hata={hata}")
