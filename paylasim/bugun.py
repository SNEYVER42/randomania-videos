"""Bir videoyu verilen günde (tarih: bugün ya da sonrası; dosya liste ise SIRA ile seçilir) Randomania'da (IG+TT aynı saat; YouTube'u kullanıcı elle paylaşır, yalnız kanal: ["YT"] yazılırsa dokunulur) yayınlatır; bugün planlı olanları kuyruğun başına atar.
Girdi: paylasim/bugun.json {mod, tarih, dosya, baslik, metin, yt_baslik, saat}. kanal: ["YT"] yalnız o kanal(lar). simdi: true hemen yayınlar. ad: {Buffer'daki adsız dosya: final/ adı}. mod=dry yalnız yazar, mod=live uygular,
mod=duzelt bugün planlı AYNI videonun dosyasını, metnini, kapağını (kapak_ms) ve YouTube başlığını yeniler (saat değişmez; saat_degis: true ise IG/TT 'saat'e alınır, randomania.csv elle güncellenir).
Buffer'da kanal başına 10 plan sınırı var: bu yüzden bugünkü gönderi yerinde yeni videoya çevrilir. Eski video
'sırada öncelikli' (IG/TT) ve yt_bekleyen.json'un başı (YT) olur; randomania_plan.py 23:50'de ilk boş güne koyar."""
import csv, io, json, os, sys, urllib.request
from datetime import datetime, timedelta, timezone
G = json.load(open("paylasim/bugun.json", encoding="utf-8")); G = G[int(os.environ.get("SIRA", 0))] if isinstance(G, list) else G; LIVE = G["mod"] == "live"
TR = timezone(timedelta(hours=3)); now = datetime.now(TR); AY = ["Oca","Şub","Mar","Nis","May","Haz","Tem","Ağu","Eyl","Eki","Kas","Ara"]
GUN = datetime.strptime(G["tarih"], "%Y-%m-%d").replace(tzinfo=TR)
if GUN.date() < now.date(): sys.exit("tarih geçmiş, bir şey yapılmadı")
print("==", G["tarih"], G["dosya"])
ORG = "6b1081fa5f2dd000780bab7c"; KAN = {"IG": "6b1082e68541f09ecb22fd00", "TT": "6b11120a8541f09ecb2b7ed0", "YT": "6b11125b8541f09ecb2b80d3"}; KAN = {k: c for k, c in KAN.items() if k in G.get("kanal", ("IG", "TT"))}  # YouTube elle paylaşılıyor
RAW = "https://raw.githubusercontent.com/SNEYVER42/randomania-videos/main/final/"; CSV, LOG, YTB = "paylasim/randomania.csv", "paylasim/buffer_gonderilen.txt", "paylasim/yt_bekleyen.json"
def gql(q, v):
    r = urllib.request.Request("https://api.buffer.com", json.dumps({"query": q, "variables": v}).encode(), {"Authorization": "Bearer " + os.environ["BUFFER_TOKEN_RANDOMANIA"], "Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(r, timeout=60))
    if d.get("errors"): sys.exit("GQL HATA: " + json.dumps(d["errors"], ensure_ascii=False)[:1200])
    return d["data"]
def planli(ch):
    d = gql('query($o:OrganizationId!,$c:[ChannelId!]){posts(input:{organizationId:$o,filter:{channelIds:$c,status:[scheduled]},sort:[{field:dueAt,direction:asc}]},first:100){edges{node{id dueAt text assets{source}}}}}', {"o": ORG, "c": [ch]})
    return [{**e["node"], "t": datetime.fromisoformat(e["node"]["dueAt"].replace("Z", "+00:00")).astimezone(TR), "f": G.get("ad", {}).get(f := ((e["node"]["assets"] or [{}])[0].get("source") or "").rsplit("/", 1)[-1], f)} for e in d["posts"]["edges"]]
rows = list(csv.reader(open(CSV, encoding="utf-8-sig").read().splitlines())); hdr, body = rows[0], rows[1:]; by = {r[1]: r for r in body}
log = set(open(LOG, encoding="utf-8").read().split()); bekle = json.load(open(YTB, encoding="utf-8")) if os.path.exists(YTB) else []
ab = {r[0] for r in csv.reader(open("paylasim/ab_secenekleri.csv", encoding="utf-8-sig"))}
h, m = map(int, G["saat"].split(":")); D = {"IG": GUN.replace(hour=h, minute=m)}; D["TT"] = D["IG"]; D["YT"] = GUN.replace(hour=20)
P = {k: planli(c) for k, c in KAN.items()}
META = {"IG": {"instagram": {"type": "reel", "shouldShareToFeed": True, "isAiGenerated": True}}, "TT": {"tiktok": {"isAiGenerated": True}},
        "YT": {"youtube": {"type": "short", "title": G["yt_baslik"], "categoryId": "24", "isAiGenerated": True}}}
def medya(k):  # kapak karesi seçimi YouTube'da yok
    return [{"video": {"url": RAW + G["dosya"] + G.get("surum", ""), **({"metadata": {"thumbnailOffset": G["kapak_ms"]}} if "kapak_ms" in G and k != "YT" else {})}}]
if G["mod"] == "durdur":  # o günün bu videosunu Buffer'dan siler; kullanıcı elle paylaşacak
    for k, c in KAN.items():
        for p in P[k]:
            if p["t"].date() == GUN.date() and p["f"].split("?")[0] == G["dosya"]: print("SİLİNDİ", k, p["t"].strftime("%H:%M"), gql('mutation($i:DeletePostInput!){deletePost(input:$i){__typename}}', {"i": {"id": p["id"]}}))
        print("GERİ OKUMA", k, [(p["f"], p["t"].strftime("%H:%M")) for p in planli(c) if p["t"].date() == GUN.date()])
    sys.exit()
if G["mod"] == "duzelt":
    hata = 0
    for k in KAN:
        L = [p for p in P[k] if p["t"].date() == GUN.date() and p["f"].split("?")[0] == G["dosya"]]
        if len(L) != 1: print(k, "bugün bu video planlı değil:", len(L)); hata += 1; continue
        t = D[k] if G.get("saat_degis") and k != "YT" else L[0]["t"]
        s = gql('mutation($i:EditPostInput!){editPost(input:$i){__typename ... on MutationError{message}}}', {"i": {"id": L[0]["id"], "mode": "customScheduled", "dueAt": t.isoformat(), "text": G["metin"], "assets": medya(k), "metadata": META[k]}})["editPost"]
        print(k, t.strftime("%H:%M"), s); hata += s["__typename"] != "PostActionSuccess"
    for k, c in KAN.items(): print("GERİ OKUMA", k, [(p["f"], p["t"].strftime("%d.%m %H:%M"), p["text"][:60]) for p in planli(c) if p["t"].date() == GUN.date()])
    sys.exit(1 if hata else 0)
def cikmis(ch):  # o gün çıkmış gönderi var mı (elle paylaşılan da sayılır)
    d = gql('query($o:OrganizationId!,$c:[ChannelId!]){posts(input:{organizationId:$o,filter:{channelIds:$c,status:[sent]},sort:[{field:dueAt,direction:desc}]},first:10){edges{node{dueAt}}}}', {"o": ORG, "c": [ch]})
    return any(e["node"]["dueAt"] and (datetime.fromisoformat(e["node"]["dueAt"].replace("Z", "+00:00")).astimezone(TR) - timedelta(hours=5)).date() == GUN.date() for e in d["posts"]["edges"])
if not G.get("fazla") and (L := [k for k, c in KAN.items() if cikmis(c)]): sys.exit(f'{L}: o gün zaten bir video çıkmış (günde 1). Kullanıcı ikinciyi istediyse bugun.json\'a "fazla": true yaz.')
for k in KAN: print("OKUMA", k, [(p["f"], p["t"].strftime("%H:%M"), p["text"][:90]) for p in P[k] if p["t"].date() == GUN.date()])
for k in KAN:
    print(k, "planlı", len(P[k]), "| bugün:", [(p["f"], p["t"].strftime("%H:%M")) for p in P[k] if p["t"].date() == GUN.date()])
    if any(p["f"] == G["dosya"] and not (G.get("simdi") and p["t"].date() == GUN.date()) for p in P[k]): sys.exit(k + ": video zaten planlı, bir şey yapılmadı")
    if D[k] < now + timedelta(minutes=5): sys.exit(k + ": saat geçmiş")
    for p in P[k]:  # silmeden önce: geri koyabilecek miyiz?
        if p["t"].date() == GUN.date() and p["f"] not in by: sys.exit(f"{k}: {p['f']} randomania.csv'de yok, silinmedi")
def kaydet():
    b = io.StringIO(); w = csv.writer(b, lineterminator="\n"); w.writerow(hdr); w.writerows(body)
    open(CSV, "w", encoding="utf-8").write(b.getvalue()); open(LOG, "w", encoding="utf-8").write("\n".join(sorted(log)) + "\n"); json.dump(bekle, open(YTB, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
hata = 0
for k, c in KAN.items():
    L = [p for p in P[k] if p["t"].date() == GUN.date()]
    print(f"[{G['mod']}] {k} {G['dosya']} -> {D[k]:%Y-%m-%d %H:%M}")
    if LIVE:  # o günün gönderisi yerinde değişir; Buffer reddederse eski video planında kalır
        i = {"mode": "customScheduled", "dueAt": D[k].isoformat(), "text": G["metin"], "assets": medya(k), "metadata": META[k]}
        if G.get("simdi"): i["mode"] = "shareNow"; del i["dueAt"]
        elif L and L[0]["t"] == D[k]: del i["mode"], i["dueAt"]  # saat aynıysa yeniden planlama: YouTube günlük sınırı buna takılıyor
        if L: s = gql('mutation($i:EditPostInput!){editPost(input:$i){__typename ... on MutationError{message}}}', {"i": {"id": L[0]["id"], **i}})["editPost"]
        else: s = gql('mutation($i:CreatePostInput!){createPost(input:$i){__typename ... on MutationError{message}}}', {"i": {"channelId": c, "schedulingType": "automatic", **i}})["createPost"]
        print("  ", s)
        if s["__typename"] != "PostActionSuccess": hata += 1; continue
    if k == "YT": bekle = [x for x in bekle if x["f"] != G["dosya"]]
    for n, p in enumerate(L):
        print(f"[{G['mod']}] {k} arkaya: {p['f']}")
        if LIVE and n: gql('mutation($i:DeletePostInput!){deletePost(input:$i){__typename}}', {"i": {"id": p["id"]}})
        if k == "YT": bekle = [x for x in bekle if x["f"] != p["f"]]; bekle.insert(0, {"f": p["f"], "text": p["text"], "title": by[p["f"]][2] + (": A mı B mi? #shorts" if p["f"] in ab else " #shorts")})
        elif p["f"] in by: by[p["f"]][3] = "sırada öncelikli"; log.discard(p["f"])
if G["dosya"] not in by: body.append([G["dosya"][:-4], G["dosya"], G["baslik"], ""])
[r for r in body if r[1] == G["dosya"]][0][3] = f"{D['IG'].day} {AY[D['IG'].month-1]} {D['IG']:%H:%M} planlı"; log.add(G["dosya"])
if LIVE:
    kaydet()
    for k, c in KAN.items(): print("GERİ OKUMA", k, [(p["f"], p["t"].strftime("%d.%m %H:%M")) for p in planli(c)])
sys.exit(1 if hata else 0)
