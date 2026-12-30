"""Merak / Bunu / Gizli: verilen günün (is[].tarih, yoksa tarih) planlı gönderisini başka videoya çevirir (eski video plan.csv'de "sırada"ya döner).
Girdi paylasim/bugun_insta.json: {mod: dry|live, tarih, is: [{kanal: merak|bunu|gizli, dosya, saat, kapak_ms, yenile}]} (yenile: aynı ad, dosya değişti). Metin insta_metin.json'dan, satır plan.csv'den gelir."""
import csv, io, json, os, re, sys, urllib.request
from datetime import datetime, timedelta, timezone
G = json.load(open("paylasim/bugun_insta.json", encoding="utf-8")); LIVE = G["mod"] == "live"; TR = timezone(timedelta(hours=3)); now = datetime.now(TR)
def gunu(j): return datetime.strptime(j.get("tarih") or G["tarih"], "%Y-%m-%d").replace(tzinfo=TR)
if any(gunu(j).date() < now.date() for j in G["is"]): sys.exit("tarih geçmiş, bir şey yapılmadı")
ORG = "6b165281eb0dc96aece224de"; KAN = {"merak": (2, "6b1652f05ead0a865d4062ac"), "bunu": (3, "6b16533b5ead0a865d4064c9"), "gizli": (4, "6b1653855ead0a865d40671a")}
AY = ["Oca","Şub","Mar","Nis","May","Haz","Tem","Ağu","Eyl","Eki","Kas","Ara"]; RAW = "https://raw.githubusercontent.com/SNEYVER42/randomania-videos/main/final/"
def gql(q, v):
    r = urllib.request.Request("https://api.buffer.com", json.dumps({"query": q, "variables": v}).encode(), {"Authorization": "Bearer " + os.environ["BUFFER_TOKEN_INSTA"], "Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(r, timeout=60))
    if d.get("errors"): sys.exit("GQL HATA: " + json.dumps(d["errors"], ensure_ascii=False)[:1200])
    return d["data"]
def bugun(ch, d0):
    d = gql('query($o:OrganizationId!,$c:[ChannelId!]){posts(input:{organizationId:$o,filter:{channelIds:$c,status:[scheduled]},sort:[{field:dueAt,direction:asc}]},first:100){edges{node{id dueAt text assets{source}}}}}', {"o": ORG, "c": [ch]})
    L = [{**e["node"], "t": datetime.fromisoformat(e["node"]["dueAt"].replace("Z", "+00:00")).astimezone(TR), "f": ((e["node"]["assets"] or [{}])[0].get("source") or "").rsplit("/", 1)[-1]} for e in d["posts"]["edges"]]
    return [p for p in L if p["t"].date() == d0.date()]
def cikmis(ch, d0):  # o gün çıkmış gönderi var mı
    d = gql('query($o:OrganizationId!,$c:[ChannelId!]){posts(input:{organizationId:$o,filter:{channelIds:$c,status:[sent]},sort:[{field:dueAt,direction:desc}]},first:10){edges{node{dueAt}}}}', {"o": ORG, "c": [ch]})
    return any(e["node"]["dueAt"] and (datetime.fromisoformat(e["node"]["dueAt"].replace("Z", "+00:00")).astimezone(TR) - timedelta(hours=5)).date() == d0.date() for e in d["posts"]["edges"])
if G["mod"] == "durdur":  # o günün planlı gönderilerini Buffer'dan siler; kullanıcı elle paylaşacak
    for j in G["is"]:
        ch = KAN[j["kanal"]][1]
        for p in bugun(ch, gunu(j)):
            if p["f"].split("?")[0] == j["dosya"]: print("SİLİNDİ", j["kanal"], p["t"].strftime("%H:%M"), gql('mutation($i:DeletePostInput!){deletePost(input:$i){__typename}}', {"i": {"id": p["id"]}}))
        d = gql('query($o:OrganizationId!,$c:[ChannelId!]){posts(input:{organizationId:$o,filter:{channelIds:$c,status:[scheduled,sent,error,sending]},sort:[{field:dueAt,direction:desc}]},first:40){edges{node{status dueAt assets{source}}}}}', {"o": ORG, "c": [ch]})
        print("GERİ OKUMA", j["kanal"], [(e["node"]["status"], e["node"]["dueAt"], ((e["node"]["assets"] or [{}])[0].get("source") or "").rsplit("/", 1)[-1]) for e in d["posts"]["edges"] if e["node"]["dueAt"][:10] == G["tarih"]])
    sys.exit()
METIN = json.load(open("paylasim/insta_metin.json", encoding="utf-8")); rows = list(csv.reader(open("paylasim/plan.csv", encoding="utf-8-sig").read().splitlines())); by = {r[1]: r for r in rows[1:]}
IS = []
for j in G["is"]:  # önce hepsini denetle, sonra dokun
    c, ch = KAN[j["kanal"]]; h, m = map(int, j["saat"].split(":")); g = gunu(j); t = g.replace(hour=h, minute=m); L = bugun(ch, g); print(j["kanal"], f"{g:%d.%m}:", [(p["f"], p["t"].strftime("%H:%M")) for p in L])
    if len(L) != 1 or L[0]["f"] not in by or j["dosya"] not in by or j["dosya"] not in METIN: sys.exit(f"{j['kanal']}: tek planlı gönderi ya da video kaydı yok, hiçbir şey yapılmadı")
    if L[0]["f"] == j["dosya"] and L[0]["t"].strftime("%H:%M") == j["saat"] and not j.get("yenile"): print("  zaten bu video ve saat"); continue
    if t < now + timedelta(minutes=5): sys.exit("saat geçmiş")
    if not j.get("fazla") and cikmis(ch, g): sys.exit(f"{j['kanal']}: o gün zaten bir video çıkmış (günde 1). Kullanıcı ikinciyi istediyse işe \"fazla\": true yaz.")
    IS.append((j, c, ch, t, L[0]))
hata = 0
for j, c, ch, t, p in IS:
    print(f"[{G['mod']}] {j['kanal']}: {p['f']} ({p['t']:%H:%M}) -> {j['dosya']} {t:%H:%M}")
    if not LIVE: continue
    s = gql('mutation($i:EditPostInput!){editPost(input:$i){__typename ... on MutationError{message}}}', {"i": {"id": p["id"], "mode": "customScheduled", "dueAt": t.isoformat(), "text": METIN[j["dosya"]], "assets": [{"video": {"url": RAW + j["dosya"], "metadata": {"thumbnailOffset": j.get("kapak_ms", 300)}}}], "metadata": {"instagram": {"type": "reel", "shouldShareToFeed": True, "isAiGenerated": True}}}})["editPost"]
    print("  ", s)
    if s["__typename"] != "PostActionSuccess": hata += 1; continue
    by[p["f"]][c] = "sırada"; by[j["dosya"]][c] = f"{t.day} {AY[t.month-1]} {t:%H:%M} planlı"
if LIVE:
    b = io.StringIO(); csv.writer(b, lineterminator="\n").writerows(rows); open("paylasim/plan.csv", "wb").write(b"\xef\xbb\xbf" + b.getvalue().encode())
for j in G["is"]: print("GERİ OKUMA", j["kanal"], [(p["f"], p["t"].strftime("%d.%m %H:%M"), p["text"][:40]) for p in bugun(KAN[j["kanal"]][1], gunu(j))])
sys.exit(1 if hata else 0)
