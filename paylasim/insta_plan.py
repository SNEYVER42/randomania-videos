"""3 insta hesabi: Buffer <-> plan.csv esitle, kanal basina 10 planliya tamamla (gunde 1: 17:30-20:30 arasi rastgele, aralik disindaki planlilari da icine ceker; gunde 2+ planli varsa fazlasini siler).
MODE=probe: sema yazdirir. MODE=dry: yapacagini yazar. MODE=live: planlar. Buffer GraphQL semasi dogrulanmadi: ilk calistirmada probe/dry bak."""
import csv, io, json, os, random, re, sys, urllib.request
from datetime import datetime, timedelta, timezone
TR = timezone(timedelta(hours=3)); MODE = os.environ.get("MODE", "dry")
TOKEN = os.environ["BUFFER_TOKEN_INSTA"]; API = os.environ.get("BUFFER_API", "https://api.buffer.com")
CH = {2: "6b1652f05ead0a865d4062ac", 3: "6b16533b5ead0a865d4064c9", 4: "6b1653855ead0a865d40671a"}
AYLAR = ["Oca","Şub","Mar","Nis","May","Haz","Tem","Ağu","Eyl","Eki","Kas","Ara"]
SKIP = {"test_paralel.mp4"}
def aksam(g): return g.replace(hour=17, minute=30, second=0, microsecond=0) + timedelta(minutes=random.randint(0, 175))  # 17:30-20:25 karisik (kullanici, 29.12.2026: 20:30'u gecmesin)
def uygun(d): return "17:30" <= f"{d:%H:%M}" <= "20:30"
RAW = "https://raw.githubusercontent.com/SNEYVER42/randomania-videos/main/final/"

def gql(q, v=None, soft=False):
    r = urllib.request.Request(API, json.dumps({"query": q, "variables": v or {}}).encode(),
        {"Authorization": "Bearer " + TOKEN, "Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(r, timeout=60))
    if d.get("errors") and soft: print("UYARI:", json.dumps(d["errors"], ensure_ascii=False)[:500]); return None
    if d.get("errors"): sys.exit("GQL HATA: " + json.dumps(d["errors"], ensure_ascii=False)[:1500])
    return d["data"]

if MODE == "probe":
    for t in ("AssetInput", "Mutation"):
        d = gql('query($n:String!){__type(name:$n){name inputFields{name type{name kind ofType{name kind ofType{name}}}} fields{name args{name type{name kind ofType{name}}}}}}', {"n": t})
        print(t, json.dumps(d["__type"], ensure_ascii=False)[:6000])
    sys.exit()

ORG = os.environ.get("BUFFER_ORG", "6b165281eb0dc96aece224de")
def posts(ch):
    out, after = [], None
    while True:
        d = gql('query($o:OrganizationId!,$c:[ChannelId!],$a:String){posts(input:{organizationId:$o,filter:{channelIds:$c,status:[scheduled,sent,draft,error]},sort:[{field:dueAt,direction:asc}]},first:100,after:$a){edges{node{id status dueAt text assets{source}}}pageInfo{endCursor hasNextPage}}}',
                {"o": ORG, "c": [ch], "a": after})["posts"]
        out += [e["node"] for e in d["edges"]]
        if not d["pageInfo"]["hasNextPage"]: return out
        after = d["pageInfo"]["endCursor"]

raw = open("paylasim/plan.csv", encoding="utf-8-sig").read()
import subprocess
FINAL = set(subprocess.check_output(["git","ls-tree","--name-only","HEAD","final/"],text=True).replace("final/","").split())
rows = list(csv.reader(raw.splitlines())); hdr, body = rows[0], rows[1:]
q = {e["file"].split("/")[-1]: e.get("ig") for e in json.load(open("queue.json"))}
METIN = json.load(open("paylasim/insta_metin.json", encoding="utf-8"))  # elle yazilan aciklamalar; queue.json'dan once gelir
now = datetime.now(TR); sent_n = new = 0; hata = []
GECE = timedelta(hours=5)  # gece 05:00'e kadar paylasilan onceki gune yazilir (panel de boyle sayar): aksamki video silinmesin
oz = lambda s: re.sub(r"[\W_]", "", (s or "")[:90].lower())[:40]
try: SAYFA = json.load(urllib.request.urlopen("https://raw.githubusercontent.com/SNEYVER42/sosyalmedya/main/merkez-son.json", timeout=30))  # hesaplarin acik sayfasindan okunan son gonderiler: Buffer elle paylasilani gormuyor
except Exception as e: SAYFA = {}; print("UYARI profil listesi okunamadi", type(e).__name__)
assert oz("Gece üçte, fırın!") == oz("gece  üçte fırın")
def fmt(dt): return f"{dt.day} {AYLAR[dt.month-1]} {dt:%H:%M} planlı"
for c, ch in CH.items():
    ps = posts(ch); hata += [p["id"] for p in ps if p["status"] == "error"]
    by = {}
    for p in ps:
        if p["dueAt"]: by[datetime.fromisoformat(p["dueAt"].replace("Z", "+00:00")).astimezone(TR).strftime("%Y-%m-%d %H:%M")] = p
    for r in body:  # planli -> paylasildi (Buffer'da gonderilmis ise)
        m = re.match(r"(\d+) (\w+) (\d\d:\d\d) planlı", r[c])
        if m:
            mo = AYLAR.index(m[2]) + 1; yr = now.year + (1 if mo < now.month - 6 else 0)
            p = by.get(f"{yr}-{mo:02d}-{int(m[1]):02d} {m[3]}")
            if p and p["status"] == "sent": r[c] = f"paylaşıldı {m[1]} {m[2]}"; sent_n += 1
    # elle paylasilan (Buffer'da dosyasi yok, metni ayni) video "paylaşıldı" olur; yoksa ikinci kez planlanir
    cikan = {oz(p["text"]): datetime.fromisoformat(p["dueAt"].replace("Z", "+00:00")).astimezone(TR) for p in ps if p["status"] == "sent" and p["dueAt"] and len(oz(p["text"])) > 15}
    cikan |= {oz(m): datetime.fromisoformat(t).replace(tzinfo=TR) for t, _, m in SAYFA.get({2: "merak", 3: "bunu", 4: "gizli"}[c], {}).get("Instagram", []) if len(oz(m)) > 15}
    bekleyen = {(a.get("source") or "").rsplit("/", 1)[-1] for p in ps if p["status"] == "scheduled" for a in (p.get("assets") or [])}
    for r in body:
        t = cikan.get(oz(METIN.get(r[1])))
        if t and (r[c] == "sırada" or r[c].endswith("planlı") and r[1] not in bekleyen):
            print(f"[{MODE}] kanal{c} elle paylaşılmış {r[1]} {t:%d.%m}"); r[c] = f"paylaşıldı {t.day} {AYLAR[t.month-1]}"; sent_n += 1
    # bugun paylasilmis video da gunun 1 hakkini doldurur (23 Aralik'ta Merak'a bu yuzden 2 video gitti)
    sched, gun = [], {now.date() for p in ps if p["status"] == "sent" and p["dueAt"] and (t := datetime.fromisoformat(p["dueAt"].replace("Z", "+00:00")).astimezone(TR) - GECE).date() == now.date()} | {now.date() for t in cikan.values() if (t - GECE).date() == now.date()}
    for p in sorted((p for p in ps if p["status"] == "scheduled"), key=lambda p: p["dueAt"]):
        dt = datetime.fromisoformat(p["dueAt"].replace("Z", "+00:00")).astimezone(TR)
        if dt.date() not in gun:
            y = aksam(dt)
            if not uygun(dt) and y > now + timedelta(minutes=15):
                print(f"[{MODE}] kanal{c} saat {dt:%Y-%m-%d %H:%M} -> {y:%H:%M}")
                if MODE == "live":
                    s = gql('mutation($i:EditPostInput!){editPost(input:$i){__typename ... on MutationError{message}}}', {"i": {"id": p["id"], "mode": "customScheduled", "dueAt": y.isoformat()}})["editPost"]
                    if s["__typename"] != "PostActionSuccess": print("UYARI Buffer reddetti:", s); y = dt
                    for r in body:
                        if r[c] == fmt(dt): r[c] = fmt(y)
                    dt = y
            yeni = METIN.get(((p.get("assets") or [{}])[0].get("source") or "").rsplit("/", 1)[-1])
            if yeni and (p.get("text") or "").strip() != yeni:  # planli gonderinin eski aciklamasini duzelt
                print(f"[{MODE}] kanal{c} metin {dt:%Y-%m-%d %H:%M} {yeni[:40]}")
                if MODE == "live":
                    s = gql('mutation($i:EditPostInput!){editPost(input:$i){__typename ... on MutationError{message}}}', {"i": {"id": p["id"], "mode": "customScheduled", "dueAt": dt.isoformat(), "text": yeni}}, soft=True)
                    if not s or s["editPost"]["__typename"] != "PostActionSuccess": print("UYARI Buffer metni reddetti:", s)
            gun.add(dt.date()); sched.append(dt); continue
        print(f"[{MODE}] kanal{c} fazla post sil {dt:%Y-%m-%d %H:%M}")  # gunde 1 kurali
        if MODE == "live" and gql('mutation($i:DeletePostInput!){deletePost(input:$i){__typename}}', {"i": {"id": p["id"]}}, soft=True) is not None:
            for r in body:
                if r[c] == fmt(dt): r[c] = "sırada"
            ps = [x for x in ps if x["id"] != p["id"]]
    used = {(a.get('source') or '').rsplit('/', 1)[-1] for p in ps for a in (p.get('assets') or [])}  # Buffer'da zaten olan videolar
    need = 10 - len(sched)
    stock = [r for r in body if r[c] == "sırada" and r[1] in FINAL and r[1] not in SKIP and r[1] not in used]
    random.shuffle(stock); last_cat = None; day = now.replace(hour=0, minute=0, second=0, microsecond=0)
    while need > 0 and stock and day < now + timedelta(days=30):
        due = aksam(day)
        if day.date() not in gun and due > now + timedelta(minutes=15):
            i = next((k for k, r in enumerate(stock) if r[1].split("_")[0] != last_cat), 0); r = stock.pop(i); last_cat = r[1].split("_")[0]
            text = METIN.get(r[1]) or q.get(r[1]) or f"{r[0]}\n\n#keşfet #reels"
            print(f"[{MODE}] kanal{c} {r[1]} -> {due:%Y-%m-%d %H:%M}")
            if MODE == "live":
                gql('mutation($i:CreatePostInput!){createPost(input:$i){__typename}}', {"i": {"channelId": ch, "schedulingType": "automatic", "mode": "customScheduled",
                    "dueAt": due.isoformat(), "text": text, "needsApproval": False, "assets": [{"video": {"url": RAW + r[1]}}], "metadata": {"instagram": {"type": "reel", "shouldShareToFeed": True}}}})
                r[c] = fmt(due)
            sched.append(due); need -= 1; new += 1
        day += timedelta(days=1)
if MODE == "live" or sent_n:
    b = io.StringIO(); w = csv.writer(b, lineterminator="\n"); w.writerow(hdr); w.writerows(body)
    open("paylasim/plan.csv", "wb").write(b"\xef\xbb\xbf" + b.getvalue().encode())
print(f"yeni={new} paylasildi={sent_n} hata={hata}")
