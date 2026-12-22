# Ortak paneller (iki Claude hesabı için)

Kullanıcı videoları tek yerden görür: GitHub Pages.
- Randomania: https://sneyver42.github.io/randomania-videos/paylasim/
- 3 insta hesabı: https://sneyver42.github.io/randomania-videos/paylasim/insta.html
- Tüm hesaplar (planlı, stok, stok bitiş tarihi): https://sneyver42.github.io/randomania-videos/paylasim/hesaplar.html
  `panel.yml` günde 4 kez `.github/scripts/ozet.py` ile üretir; elle güncellenmez, repoya yazılmaz.

Sayfalara/artifact'lere elle dokunma. Sadece CSV güncelle, commit + push:
- Randomania videosu üretilince ya da planı değişince: `paylasim/randomania.csv` (anahtar,final,baslik,durum).
  durum: `paylaşıldı 12 Ara` | `13 Ara 21:40 planlı` (yalnız Buffer'daysa) | `sırada`
- 3 insta hesabı: `paylasim/plan.csv` (ilk 3 hesap sütunu).
Önizlemeleri (previews/<anahtar>.mp4, 540p) GitHub Actions `previews` iş akışı otomatik üretir.

## Hangi video hangi hesaba (kullanıcı kuralı, 13 Ara)
Yeni video çıkınca:
- **Randomania** (`randomania.csv`): yalnız A/B seçimli hikâyeler ve Gemini videoları.
- **3 insta hesabı** (`plan.csv`, @merak/@bunu/@gizli sütunları `sırada`): hepsi, A/B ve Gemini dahil her yeni video.
Yani A/B ve Gemini videosu iki listeye de eklenir; diğer videolar sadece plan.csv'ye.

## Randomania Buffer otomasyonu (GitHub Actions)
- `randomania-plan.yml` her gün 23:50 TR'de `paylasim/randomania_plan.py`'yi çalıştırır (secret: `BUFFER_TOKEN_RANDOMANIA`).
- Buffer'da paylaşılanları `paylaşıldı` yapar, boş yerleri (kanal başına 10) rastgele sırayla IG/TT/YT'ye aynı saatte doldurur, günde 1 video, 20:00–22:00.
- **KURAL: Paylaşım sırası rastgeledir;** yeni eklenen videolar sona bırakılmaz (Randomania ve 3 insta hesabı, ikisi de `random.shuffle`).
- **KURAL: Eski videolar asla tekrar paylaşılmaz.** Durumu `sırada` olmayan ya da `paylasim/buffer_gonderilen.txt` içinde olan hiçbir video yeniden planlanmaz. Bu dosyadan satır silinmez.
- Claude'lar artık Buffer'a elle ekleme yapmaz, zamanlanmış görev kurmaz; yeni videoyu `randomania.csv`'ye `sırada` olarak eklemek yeter.
