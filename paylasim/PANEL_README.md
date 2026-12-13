# Ortak paneller (iki Claude hesabı için)

Kullanıcı videoları tek yerden görür: GitHub Pages.
- Randomania: https://sneyver42.github.io/randomania-videos/paylasim/
- 3 insta hesabı: https://sneyver42.github.io/randomania-videos/paylasim/insta.html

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
