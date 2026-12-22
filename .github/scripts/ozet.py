"""Tüm hesapların planlı / stok özetini tek JSON'a toplar (paylasim/hesaplar.html okur).
Kullanım: ozet.py <depoların klasörü> <çıktı.json>. Depolar --no-checkout klonlanır; dosyalar git'ten okunur, hiçbir şey değiştirilmez."""
import ast, csv, json, re, subprocess, sys
from collections import Counter
from datetime import date, datetime, timedelta, timezone

TR = timezone(timedelta(hours=3))
AYLAR = ["Oca", "Şub", "Mar", "Nis", "May", "Haz", "Tem", "Ağu", "Eyl", "Eki", "Kas", "Ara"]
KOK = sys.argv[1] if len(sys.argv) > 1 else "."


def git(depo, *a):
    return subprocess.check_output(["git", "-C", f"{KOK}/{depo}", *a], text=True)


def oku(depo, yol):
    return git(depo, "show", f"HEAD:{yol}").lstrip("\ufeff")


def videolar(depo):
    return {x.rsplit("/", 1)[-1] for x in git(depo, "ls-tree", "-r", "--name-only", "HEAD", "final/").splitlines()}


def tarih(durum, simdi):
    """'25 Ara 21:25 planlı' -> ISO saat; planlı değilse None."""
    m = re.match(r"(\d+) (\S+) (\d\d):(\d\d) planlı", durum)
    if not m:
        return None
    ay = AYLAR.index(m[2]) + 1
    yil = simdi.year + (1 if ay < simdi.month - 6 else 0)
    return datetime(yil, ay, int(m[1]), int(m[3]), int(m[4]), tzinfo=TR).isoformat()


def bitis(planli, stok, gunde, bugun):
    """Yarından başlayıp boş paylaşım yerlerini stokla doldurur; son paylaşım gününü döndürür."""
    dolu = Counter(p["t"][:10] for p in planli)
    gelecek = [g for g in dolu if g >= bugun.isoformat()]
    if not stok or not gunde:
        return max(gelecek, default=None)
    g = bugun
    while stok > 0:
        g += timedelta(days=1)
        stok -= max(0, gunde - dolu[g.isoformat()])
    return max([g.isoformat(), *gelecek])


def hesap(ad, platform, gunde, satirlar, simdi, link=None):
    """satirlar: (başlık, durum, dosya, engel). durum: ISO saat (planlı) | 'p' (paylaşıldı) | 's' (sırada)."""
    planli = sorted(({"b": b, "t": d} for b, d, _, _ in satirlar if d not in ("p", "s")), key=lambda x: x["t"])
    stok = [b for b, d, _, e in satirlar if d == "s" and not e]
    return {"ad": ad, "platform": platform, "gunde": gunde, "planli": planli, "stok": stok,
            "engel": [{"b": b, "n": e} for b, d, _, e in satirlar if d == "s" and e],
            "paylasilan": sum(d == "p" for _, d, _, _ in satirlar),
            "bitis": bitis(planli, len(stok), gunde, simdi.date()), "link": link}


def durum(x, simdi):
    return "p" if x.startswith("paylaşıldı") else tarih(x, simdi) or "s"


def topla(simdi):
    H, R = [], "randomania-videos"
    var = videolar(R)
    # Kurallar insta_plan.py ile aynı kalsın diye SKIP listesi oradan okunur
    skip = ast.literal_eval(re.search(r"^SKIP = (.+)$", oku(R, "paylasim/insta_plan.py"), re.M)[1])

    def engel(f):
        if f not in var:
            return "video dosyası henüz yok"
        if f in skip or f.startswith("gece") or "test" in f.lower():
            return "otomasyon bunu planlamıyor"

    satir = list(csv.reader(oku(R, "paylasim/plan.csv").splitlines()))
    for i in (2, 3, 4):
        H.append(hesap(satir[0][i], "Instagram", 2, [(r[0], durum(r[i], simdi), r[1], engel(r[1])) for r in satir[1:] if r and r[i]], simdi, "insta.html"))
    satir = list(csv.reader(oku(R, "paylasim/randomania.csv").splitlines()))[1:]
    H.append(hesap("Randomania", "Instagram · TikTok · YouTube", 1,
                   [(r[2], durum(r[3], simdi), r[1], None if r[1] in var else "video dosyası henüz yok") for r in satir if r], simdi, "./"))

    A = "animasyontarih-videos"
    var_a = videolar(A)
    satir = list(csv.reader(oku(A, "paylasim/plan.csv").splitlines()))[1:]
    H.append(hesap("@animasyontarih", "Instagram · TikTok", 1,
                   [(r[0], durum(r[2], simdi), r[1], None if r[1] in var_a else "video dosyası henüz yok") for r in satir if r], simdi))

    E = "SNEYVER42-esnaf-sokagi"
    var_e, satir = videolar(E), []
    for v in json.loads(oku(E, "paylasim/kuyruk.json")):
        if v.get("atlandi"):
            continue
        f = v["dosya"].rsplit("/", 1)[-1]
        baslik = f"{f.split('_')[0].upper()} · " + re.split(r"[\n\U00010000-\U0010ffff]", v["aciklama"])[0].strip()
        d = "p" if v.get("paylasildi") else v["planlandi"].replace(" ", "T") + ":00+03:00" if v.get("planlandi") else "s"
        satir.append((baslik, d, f, None if f in var_e else "video dosyası henüz yok"))
    H.append(hesap("@esnafsokagi.ai", "Instagram · TikTok", 1, satir, simdi, "https://sneyver42.github.io/SNEYVER42-esnaf-sokagi/"))

    N = "nur-yolu-videos"
    plan = json.loads(oku(N, "paylasim/plan.json"))
    bilinen = {p.get(k) for p in plan for k in ("dosya", "eski")}
    satir = [(p["metin"].split("\n")[0], p.get("instagram") or p["tiktok"], p["dosya"], None) for p in plan]
    satir += [(f, "s", f, None) for f in sorted(videolar(N)) if f.endswith(".mp4") and f not in bilinen]
    H.append(hesap("Nur Yolu (nuryolutr)", "Instagram · TikTok", 0, satir, simdi))
    return {"guncelleme": simdi.isoformat(timespec="minutes"), "hesaplar": H}


# Kendi kendini sınama: yıl dönümü ve stok bitiş hesabı
_s = datetime(2026, 12, 22, 15, 0, tzinfo=TR)
assert tarih("2 Oca 20:10 planlı", _s) == "2027-01-02T20:10:00+03:00" and tarih("sırada · 2 Oca 20:10", _s) is None
assert bitis([{"t": "2026-12-23T10:00"}, {"t": "2026-12-23T20:00"}], 3, 2, date(2026, 12, 22)) == "2026-12-25"
assert bitis([{"t": "2026-12-22T20:00"}], 0, 0, date(2026, 12, 22)) == "2026-12-22"

if __name__ == "__main__":
    d = topla(datetime.now(TR))
    json.dump(d, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False)
    for h in d["hesaplar"]:
        print(h["ad"], "| günde", h["gunde"], "| planlı", len(h["planli"]), "| stok", len(h["stok"]), "| engel", len(h["engel"]), "| biter", h["bitis"])
