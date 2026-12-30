"""Randomania (IG/TT/YT): Buffer <-> randomania.csv esitle, bos yerleri sıradaki videolarla doldur.
- Buffer'da gonderilmis planlilar -> "paylaşıldı <gün ay>"
- Kanal basina en fazla 10 planli (ucretsiz plan). Instagram ve TikTok ayni gun ayni saatte, gunde 1 video, 17:30-20:30 arasi karisik.
- YouTube HER GUN 20:00: ucretsiz Buffer kanal basina 24 saatte 1 Shorts gonderir; saat bir onceki gunden erkene dusunce video cikmiyordu.
  Sinira takilan video bos gune yeniden planlanir; YouTube'da yer yoksa video paylasim/yt_bekleyen.json'da bekler.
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
        d = gql('query($o:OrganizationId!,$c:[ChannelId!],$a:String){posts(input:{organizationId:$o,filter:{channelIds:$c,status:[scheduled,sent,error]},sort:[{field:dueAt,direction:asc}]},first:100,after:$a){edges{node{id status error{message} dueAt text assets{source}}}pageInfo{endCursor hasNextPage}}}',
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
def aksam(g): return g.replace(hour=17, minute=30, second=0, microsecond=0) + timedelta(minutes=random.randint(0, 175))  # 17:30-20:25 karisik (kullanici, 29.12.2026: 20:30'u gecmesin)
def uygun(d): return "17:30" <= f"{d:%H:%M}" <= "20:30"
METIN = json.load(open("paylasim/insta_metin.json", encoding="utf-8"))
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

oz = lambda s: re.sub(r"[\W_]", "", (s or "")[:90].lower())[:40]
try: SAYFA = json.load(urllib.request.urlopen("https://raw.githubusercontent.com/SNEYVER42/sosyalmedya/main/merkez-son.json", timeout=30)).get("rnd", {})  # Buffer elle paylasilani gormuyor
except Exception as e: SAYFA = {}; print("UYARI profil listesi okunamadi", type(e).__name__)
cikan = {oz(p["text"]): tr(p["dueAt"]) for ch in (IG, TT) for p in P[ch] if p["status"] == "sent" and p["dueAt"] and len(oz(p["text"])) > 15}
cikan |= {oz(m): datetime.fromisoformat(t).replace(tzinfo=TR) for s in ("Instagram", "TikTok") for t, _, m in SAYFA.get(s, []) if len(oz(m)) > 15}
for r in body:  # elle paylasilan video (Buffer'da dosyasi yok, metni ayni) ikinci kez planlanmaz
    if r[3].startswith("sırada") and (t := cikan.get(oz(METIN.get(r[1])))):
        print(f"[{MODE}] elle paylaşılmış {r[1]} {t:%d.%m}"); r[3] = f"paylaşıldı {t.day} {AY[t.month-1]}"; log.add(r[1]); sent_n += 1

def istek(ad, tip, girdi):
    if MODE != "live": return True
    r = gql("mutation($i:%s!){%s(input:$i){__typename ... on MutationError{message}}}" % (tip, ad), {"i": girdi})[ad]
    if r["__typename"] != "PostActionSuccess": print("UYARI Buffer reddetti:", ad, r)
    return r["__typename"] == "PostActionSuccess"
def fmt(d): return f"{d.day} {AY[d.month-1]} {d:%H:%M} planlı"
yeni_saat = {}  # araligin disindaki planlilar: Instagram ve TikTok birlikte ayni yeni saate
for ch in (IG, TT):
    for p in P[ch]:
        if p["status"] != "scheduled" or not p["dueAt"] or uygun(e := tr(p["dueAt"])): continue
        y = yeni_saat.setdefault(e, aksam(e))
        if y < now + timedelta(minutes=15): continue
        print(f"[{MODE}] saat {'IG' if ch == IG else 'TT'} {e:%Y-%m-%d %H:%M} -> {y:%H:%M}")
        if istek("editPost", "EditPostInput", {"id": p["id"], "mode": "customScheduled", "dueAt": y.isoformat()}):
            p["dueAt"] = y.isoformat()
            if ch == IG:
                for r in body:
                    if r[3] == fmt(e): r[3] = fmt(y)

sched = [tr(p["dueAt"]) for ch in (IG, TT) for p in P[ch] if p["status"] == "scheduled" and p["dueAt"]]
need = 10 - max(sum(p["status"] == "scheduled" for p in P[ch]) for ch in (IG, TT))

YTB = "paylasim/yt_bekleyen.json"
yt_bekleyen = json.load(open(YTB, encoding="utf-8")) if os.path.exists(YTB) else []  # [{f, text, title}]
yt_bekleyen = list({x["f"]: x for x in reversed(yt_bekleyen)}.values())[::-1]  # ayni video bir kez
yt_var = {((p.get("assets") or [{}])[0].get("source") or "").rsplit("/", 1)[-1].split("?")[0] for p in P[YT]}  # YouTube'da planli, cikmis ya da yeniden planlanacak
yt_bekleyen = [x for x in yt_bekleyen if x["f"] not in yt_var]
def ytsaat(d): return d.astimezone(TR).replace(hour=20, minute=0, second=0, microsecond=0)
yt_dolu = set()
yt_yer = 10 - sum(p["status"] == "scheduled" for p in P[YT])
yt_son = max((tr(p["dueAt"]) for p in P[YT] if p["status"] == "sent" and p["dueAt"]), default=now - timedelta(days=9))
def yt_gun():  # son cikandan 24 saat sonraki ilk bos gun, 20:00 (ayni saatte birkac dakika gecikme sorun degil)
    y = ytsaat(now)
    while y.date() in yt_dolu or y <= now + timedelta(minutes=30) or y < yt_son + timedelta(hours=23, minutes=45): y += timedelta(days=1)
    return y
yt_dolu = {tr(p["dueAt"]).date() for p in P[YT] if p["status"] == "scheduled" and p["dueAt"]}
for p in sorted((p for p in P[YT] if p["status"] == "scheduled" and p["dueAt"]), key=lambda p: p["dueAt"]):  # planli YouTube gonderilerini 20:00'ye ceker
    d = tr(p["dueAt"]); y = ytsaat(d)
    if d == y or d < now + timedelta(minutes=10): continue
    if y < yt_son + timedelta(hours=23, minutes=45) or y < now + timedelta(minutes=15): y = yt_gun()  # son cikana 24 saatten yakin: Buffer reddeder, ilk bos gune gider
    print(f"[{MODE}] YouTube saat {d:%Y-%m-%d %H:%M} -> {y:%Y-%m-%d %H:%M}")
    if istek("editPost", "EditPostInput", {"id": p["id"], "mode": "customScheduled", "dueAt": y.isoformat()}): p["dueAt"] = y.isoformat(); yt_dolu.add(y.date())
def yt_ekle(f, text, title):
    y = yt_gun(); print(f"[{MODE}] YouTube {f} -> {y:%Y-%m-%d %H:%M}")
    ok = istek("createPost", "CreatePostInput", {"channelId": YT, "schedulingType": "automatic", "mode": "customScheduled", "dueAt": y.isoformat(), "text": text,
        "assets": [{"video": {"url": RAW + f}}], "metadata": {"youtube": {"type": "short", "title": title[:100], "categoryId": "24", "isAiGenerated": True}}})
    if ok: yt_dolu.add(y.date()); yt_var.add(f)
    return ok
for p in sorted((p for p in P[YT] if p["status"] == "error" and "daily posting limit" in ((p.get("error") or {}).get("message") or "")), key=lambda p: p["dueAt"]):
    if yt_yer <= 0: break
    y = yt_gun(); print(f"[{MODE}] YouTube cikmayan video {tr(p['dueAt']):%d.%m} -> {y:%Y-%m-%d %H:%M}")
    if istek("editPost", "EditPostInput", {"id": p["id"], "mode": "customScheduled", "dueAt": y.isoformat()}): yt_dolu.add(y.date()); yt_yer -= 1
while yt_yer > 0 and yt_bekleyen and yt_ekle(**yt_bekleyen[0]): yt_bekleyen.pop(0); yt_yer -= 1
busy = {d.date() for d in sched}
def when(r):
    m = re.search(r"(\d+) (\w+) (\d\d:\d\d)", r[3]); return parse(m[1], m[2], m[3], now) if m else now + timedelta(days=400)
stock = [r for r in body if r[3].startswith("sırada") and r[1] not in log]
random.shuffle(stock)  # KURAL: rastgele sira; yeni videolar sona birakilmaz
stock.sort(key=lambda r: "öncelikli" not in r[3])  # bugun.py ile arkaya atilan video ilk bos gune girer

def caption(r):
    t = r[2]; a, b = ab.get(r[1], (None, None))
    if r[1] in METIN:  # elle yazilmis aciklama; etiketleri sonda
        g, e = METIN[r[1]].rsplit("\n\n", 1); e = " ".join(x for x in e.split() if x not in ("#keşfet", "#reels"))
        return f"{g}\n\nBu video yapay zekâ ile üretildi.\n#yapayzeka {e} #randomania", f"{t}: A mı B mi? #shorts" if a else f"{t} #shorts"
    if a: return (f"{t}\n\nA: {a}\nB: {b}\n\nA mı, B mi? İkinci bölümü yorumlara göre yapıyoruz.\n\nBu video yapay zekâ ile üretildi.\n#yapayzeka #gizem #randomania",
                  f"{t}: A mı B mi? #shorts")
    return (f"{t}\n\nBu video yapay zekâ ile üretildi.\n#yapayzeka #gizem #randomania", f"{t} #shorts")

satir = {r[1]: r for r in body}
def esitle():  # planli gonderilerin eski aciklamasini insta_metin.json'dakiyle yeniler
    for ch in (IG, TT, YT):
        for p in P[ch]:
            f = ((p.get("assets") or [{}])[0].get("source") or "").rsplit("/", 1)[-1].split("?")[0]
            if p["status"] != "scheduled" or not p["dueAt"] or f not in satir or f not in METIN or tr(p["dueAt"]) < now + timedelta(minutes=15): continue
            text = caption(satir[f])[0]
            if (p.get("text") or "").strip() == text: continue
            print(f"[{MODE}] metin { {IG: 'IG', TT: 'TT', YT: 'YT'}[ch] } {tr(p['dueAt']):%d.%m} {f}")
            istek("editPost", "EditPostInput", {"id": p["id"], "mode": "customScheduled", "dueAt": (ytsaat(tr(p["dueAt"])) if ch == YT else tr(p["dueAt"])).isoformat(), "text": text})
esitle()

new = 0
for r in stock:
    if need <= 0: break
    due = aksam(now)  # en yakin bos gunden basla; eski 'sırada · tarih' yok sayilir
    while due.date() in busy or due <= now + timedelta(minutes=30): due += timedelta(days=1)
    text, title = caption(r)
    print(f"[{MODE}] {r[1]} -> {due:%Y-%m-%d %H:%M}")
    if MODE == "live":
        base = {"schedulingType": "automatic", "mode": "customScheduled", "dueAt": due.isoformat(), "text": text, "assets": [{"video": {"url": RAW + r[1]}}]}
        for ch, meta in ((IG, {"instagram": {"type": "reel", "shouldShareToFeed": True, "isAiGenerated": True}}),
                         (TT, {"tiktok": {"isAiGenerated": True}})):
            res = gql('mutation($i:CreatePostInput!){createPost(input:$i){__typename ... on MutationError{message}}}', {"i": {**base, "channelId": ch, "metadata": meta}})
            if res["createPost"]["__typename"] != "PostActionSuccess": sys.exit(f"Buffer reddetti ({r[1]}): {res}")
        r[3] = f"{due.day} {AY[due.month-1]} {due:%H:%M} planlı"; log.add(r[1])
    if r[1] in yt_var or any(x["f"] == r[1] for x in yt_bekleyen): pass  # geriye atilmis video YouTube'da zaten var
    elif yt_yer > 0 and not yt_bekleyen and yt_ekle(r[1], text, title): yt_yer -= 1
    else: yt_bekleyen.append({"f": r[1], "text": text, "title": title})
    busy.add(due.date()); need -= 1; new += 1

if MODE == "live" or sent_n:
    b = io.StringIO(); w = csv.writer(b, lineterminator="\n"); w.writerow(hdr); w.writerows(body)
    open(CSV, "w", encoding="utf-8").write(b.getvalue())
    open(LOG, "w", encoding="utf-8").write("\n".join(sorted(log)) + "\n")
    if MODE == "live": json.dump(yt_bekleyen, open(YTB, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"yeni={new} paylasildi={sent_n} bos_yer_kaldi={max(need,0)} yt_bekleyen={[x['f'] for x in yt_bekleyen]} hata={hata}")
