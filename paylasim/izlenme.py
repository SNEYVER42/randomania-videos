"""3 insta: Buffer'da gönderilmiş her videonun izlenmesi -> izlenme.json + izlenme.html (kaç kat = izlenme / o hesabın ortancası).
Env: BUFFER_TOKEN. Yalnız okur, plan değiştirmez. test: python3 izlenme.py test"""
import csv, difflib, html, json, re, statistics, sys
from datetime import datetime, timedelta
from saat_analiz import TR, gql
KANAL = {"6b1652f05ead0a865d4062ac": "merak", "6b16533b5ead0a865d4064c9": "bunu", "6b1653855ead0a865d40671a": "gizli"}
GUN = 90; YENI_SAAT = 48  # 48 saatten yeni paylaşım sayısı oturmadığı için sıralamaya girmez

def topla(kayit, simdi):  # kayit: [{hesap,video,ad,tarih(datetime),izlenme,...}]
    eski = [k for k in kayit if simdi - k["tarih"] >= timedelta(hours=YENI_SAAT)]
    med = {h: statistics.median([k["izlenme"] for k in eski if k["hesap"] == h]) or 1 for h in {k["hesap"] for k in eski}}
    v = {}
    for k in eski: v.setdefault(k["video"], []).append({**k, "kat": round(k["izlenme"] / med[k["hesap"]], 2)})
    out = [{"video": f, "ad": p[0]["ad"], "toplam": sum(x["izlenme"] for x in p), "kat": round(statistics.mean(x["kat"] for x in p), 2),
            "paylasim": [{**{a: x[a] for a in ("hesap", "izlenme", "kat", "sure", "begeni", "yorum", "gonderme", "kaydetme")}, "tarih": x["tarih"].strftime("%Y-%m-%d %H:%M")} for x in sorted(p, key=lambda x: -x["izlenme"])]} for f, p in v.items()]
    return {"ortanca": med, "bekleyen": len(kayit) - len(eski), "videolar": sorted(out, key=lambda x: -x["kat"])}

def test():
    s = datetime(2026, 1, 10, 12, tzinfo=TR); k = lambda h, f, i, g: {"hesap": h, "video": f, "ad": f, "tarih": s - timedelta(days=g), "izlenme": i, "sure": 0, "begeni": 0, "yorum": 0, "gonderme": 0, "kaydetme": 0}
    r = topla([k("a", "x", 100, 5), k("a", "y", 10, 5), k("a", "z", 10, 5), k("b", "x", 20, 5), k("a", "yeni", 999, 1)], s)
    assert r["videolar"][0]["video"] == "x" and r["videolar"][0]["kat"] == 5.5 and r["bekleyen"] == 1 and len(r["videolar"]) == 3
    p = [["Şivlilik ve Fener", "s.mp4", "paylaşıldı 9 Oca", "", ""], ["Ördek", "o.mp4", "paylaşıldı 9 Oca", "", ""]]; t = datetime(2026, 1, 9, tzinfo=TR)
    assert esle(p, {}, "merak", "x", "Şivlilik ne demek?", t) == "s.mp4" and esle(p, {"m": "o.mp4"}, "merak", "x", "m", t) == "o.mp4" and esle(p, {}, "bunu", "x", "başka", t) is None; print("test tamam")

AYLAR = "Oca Şub Mar Nis May Haz Tem Ağu Eyl Eki Kas Ara".split(); SUTUN = {"merak": 2, "bunu": 3, "gizli": 4}
def esle(satir, kuyruk, hesap, kaynak, metin, t):  # Buffer kaydı -> plan.csv dosyası: ad, metin, sonra o gün paylaşılanlar
    if kaynak in {r[1] for r in satir}: return kaynak
    if metin in kuyruk: return kuyruk[metin]
    b = lambda r: difflib.SequenceMatcher(None, r[0].lower(), metin[:len(r[0]) + 5].lower()).ratio()
    gun = [r for r in satir if re.fullmatch(rf"paylaşıldı {t.day} {AYLAR[t.month - 1]}", r[SUTUN[hesap]].strip())]
    return next((r[1] for r in satir if len(r[0]) > 5 and metin.startswith(r[0])), None) or (max(gun, key=b)[1] if gun and (len(gun) == 1 or b(max(gun, key=b)) >= .5) else None)

def cek():
    satir = [r for r in csv.reader(open("paylasim/plan.csv", encoding="utf-8-sig")) if len(r) > 4][1:]; ad = {r[1]: r[0] for r in satir}
    kuyruk = {(q.get("ig") or "").strip(): q["file"].split("/")[-1] for q in json.load(open("queue.json", encoding="utf-8")) if q.get("ig")}
    org = gql("{account{organizations{id}}}")["account"]["organizations"][0]["id"]; bas = (datetime.now(TR) - timedelta(days=GUN)).isoformat(); out, after, tip = [], None, set()
    while True:
        d = gql('query($o:OrganizationId!,$c:[ChannelId!],$a:String,$s:DateTime){posts(input:{organizationId:$o,filter:{channelIds:$c,status:[sent],dueAt:{start:$s}}},first:100,after:$a){edges{node{channelId sentAt text assets{source} metrics{type value}}}pageInfo{endCursor hasNextPage}}}', {"o": org, "c": list(KANAL), "a": after, "s": bas})["posts"]
        for e in d["edges"]:
            n = e["node"]; m = {x["type"]: x["value"] for x in (n.get("metrics") or [])}; tip |= set(m)
            if not n["sentAt"] or "views" not in m: continue
            h = KANAL[n["channelId"]]; t = datetime.fromisoformat(n["sentAt"].replace("Z", "+00:00")).astimezone(TR); metin = (n["text"] or "").strip()
            f = esle(satir, kuyruk, h, ((n.get("assets") or [{}])[0].get("source") or "").split("?")[0].rsplit("/", 1)[-1], metin, t) or re.split(r"\s*(?:👀|Yorumlara yaz|#)", metin.split("\n")[0])[0][:70]
            g = lambda *a: int(next((m[x] for x in a if x in m), 0) or 0)
            out.append({"hesap": h, "video": f, "ad": ad.get(f) or f, "tarih": t, "sure": round(float(m.get("averageTimeWatched") or 0), 1), "izlenme": g("views"), "begeni": g("likes", "reactions"), "yorum": g("comments"), "gonderme": g("shares"), "kaydetme": g("saves")})
        if not d["pageInfo"]["hasNextPage"]: print("ölçümler:", sorted(tip)); return out
        after = d["pageInfo"]["endCursor"]

def sayfa(r):
    e = html.escape; say = lambda n: f"{n:,}".replace(",", ".")
    def kart(i, v):
        k = v["video"][:-4] if v["video"].endswith(".mp4") else None
        vid = f'<video src="/randomania-videos/previews/{e(k)}.mp4#t=0.5" controls playsinline preload="metadata"></video>' if k else ""
        return f'<article>{vid}<div><h3>{i}. {e(v["ad"])}</h3><p class="k">Olağanın {str(v["kat"]).replace(".", ",")} katı</p><p>' + "<br>".join(f'{x["hesap"]}: <b>{say(x["izlenme"])}</b> izlenme, ortalama {str(x["sure"]).replace(".", ",")} sn izlenmiş, {say(x["begeni"])} beğeni, {x["tarih"][8:10]}.{x["tarih"][5:7]} {x["tarih"][11:]}' for x in v["paylasim"]) + "</p></div></article>"
    V = r["videolar"]; son = [v for v in V[10:]][-5:]
    return f'''<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Hangi video tuttu</title><style>
*{{box-sizing:border-box}}body{{margin:0 auto;max-width:900px;padding:20px 16px 40px;background:#f4ead8;color:#3b2516;font:16px/1.45 system-ui,sans-serif}}h1{{font-size:24px;margin:0}}h2{{font-size:19px;margin:28px 0 10px}}h3{{font-size:16px;margin:0}}p{{margin:4px 0}}
article{{display:flex;gap:12px;background:#fffaf0;border-radius:12px;padding:10px;margin:10px 0;box-shadow:0 1px 4px #0002}}video{{width:90px;aspect-ratio:9/16;border-radius:8px;background:#2a1a10;flex:none}}.k{{font-weight:700;color:#17803d}}.az .k{{color:#b3261e}}</style></head><body>
<h1>Hangi video tuttu?</h1><p>3 insta, {e(r["guncelleme"])}. {len(V)} video karşılaştırıldı; son 48 saatte paylaşılan {r["bekleyen"]} gönderi henüz sayılmadı.</p><p>Hesapların olağan izlenmesi (ortanca): {", ".join(f"{h} {say(round(m))}" for h, m in r["ortanca"].items())}.</p>
<h2>En çok tutan 10 video</h2>{"".join(kart(i, v) for i, v in enumerate(V[:10], 1))}<h2>En az tutan {len(son)} video</h2><div class="az">{"".join(kart(len(V) - len(son) + i, v) for i, v in enumerate(son, 1))}</div></body></html>'''

if __name__ == "__main__":
    if sys.argv[1:] == ["test"]: sys.exit(test())
    s = datetime.now(TR); r = {"guncelleme": s.strftime("%d.%m.%Y %H:%M"), **topla(cek(), s)}
    json.dump(r, open("paylasim/izlenme.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); open("paylasim/izlenme.html", "w", encoding="utf-8").write(sayfa(r))
    for v in r["videolar"][:5]: print(v["kat"], v["ad"], v["toplam"])
