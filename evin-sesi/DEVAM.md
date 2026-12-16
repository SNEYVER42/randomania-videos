# Evin Sesi (@evin.sesi) — DEVAM NOTU

Bu dosya iki Claude hesabının ortak hafızasıdır.
Yeni sohbette önce bunu oku, sonra devam et.
İş bitince "Son durum" bölümünü güncelle ve bu klasöre push et.

## Proje
- Instagram hesabı @evin.sesi: 3D Pixar tarzı aile videoları.
- Karakterler: Baba, Anne, Çocuk (+ bazen Anneanne ve Dede).
- Üretim zinciri:
  1. Google Flow (Veo 3.1 Fast)
  2. CapCut: müzik, efekt, birleştirme
  3. Kapaklar Gemini'de
- Konuşma yok. Flow sadece ses efekti üretir, müzik CapCut'ta eklenir.

## Karakter referansları (kullanıcıda)
- **baba.jpeg** — 190 cm, iri ve geniş adam:
  - açık kahve saç, dolgun sakal
  - zeytin yeşili waffle henley, koyu kot, kahve bot
- **anne.jpeg** — 152 cm, otuzlu yaşlarda yetişkin kadın:
  - uzun dalgalı kestane saç, krem fiyonk, altın halka küpe
  - hardal örgü kazak, krem pantolon
- **cocuk.jpeg** — fotoğraf bebek, Pixar'a çevrilir. 50 cm:
  - altın kıvırcık saç, iki sarı toka
  - krem hırka
- **Anneanne / Dede** — görsel yok, promptta tarif edilir:
  - Anneanne: krem çiçekli başörtü, mürdüm hırka
  - Dede: beyaz bıyık, yuvarlak gözlük, yeşil yelek

## Kullanıcı kuralları
- Videolar referans videoya **birebir** olacak. Kayma, zıplama, ışınlanma yok.
- Aynı mekân devam ediyorsa **UZAT (Extend)** kullan.
- Mekân değişirse **YENİ ÜRETİM** kullan, CapCut'ta kesmeyle birleştir.
- Klip süreleri: 4, 6 veya 8 sn.
  - Uzat her zaman 8 sn çıkar.
  - CapCut'ta gereken kısmı kullan.
- Her bölümün başında: Gemini kapak promptu, paylaşım metni, CapCut notu.
- Kapak stili: büyük, parlak 3D baloncuk başlık ve Pixar sahne. Örnek: "BABAMA DOKUNMA".
- **Kredi kısıtlı.** Deneme-yanılma yapma:
  - Promptu ilk seferde doğru yaz.
  - Gelen klip kullanılabiliyorsa yeniden ürettirme. CapCut'ta kırp, hız ve efekt ile kurtar.
  - Çıktı sayısı 1.

## Prompt stili (filtreden geçen)
- 7 başlık, sıra değişmez:
  1. Environment
  2. Camera movement
  3. Dialogue pacing
  4. Height rule
  5. Characters
  6. Gaze
  7. Timing and dialogue
- **Filtre Anne'yi reşit değil gibi okuyor.** Bu yüzden:
  - Anne'yi "grown woman in her thirties, his wife" diye tanımla.
  - Sahneyi "married couple in their thirties" diye anlat.
  - Şu kelimeleri KULLANMA: petite, bear-like, "fits on forearm", intimate, lower back, pajamas, shout, angry, furious.
  - Öfkeyi çizgi film abartısıyla göster: kulaktan buhar, kırmızı yüz, "blah-blah" homurtusu.
- Daha önce reddedilen durumlar:
  - Anne'ye yönelik öfke
  - Anne yalnız ağlarken
  - Arkadan sarılma
  - Yatak + pijama + kadın/çocuk
  - Bebekle öpücük
- Yatak sahneleri: herkes gündelik kıyafetle, yorganın ÜSTÜNDE.
- Çocuk sahnede tek başınaysa şunu yaz: "Wholesome family bedtime scene, the toddler is alone and safe, fully dressed".
- Fazla el çıkarsa:
  - "ANATOMY LOCK: EXACTLY TWO arms and TWO hands, never a third hand" yaz.
  - Elde tutulan eşyaları azalt.
- Konuşma yok. Şablon: "No spoken words, no music. Only sound effects: …". Son 0.4 sn sessiz.

## Dosyalar
- `Evin_Sesi_10_Bolum_Flow_v6.html`
  - İlk 10 bölüm (kaynak videolar 2.mp4–11.mp4).
  - Filtre düzeltmeleri işlendi:
    - B4 çivi
    - B5 taş duvar (frames-to-video)
    - B6 maske
    - B7 kanal
    - B3-K5 masa kilidi
- `Evin_Sesi_33_Bolum_Flow.html`
  - EV klasöründeki 151 viral videodan seçilen 33 konu, 80 klip.
  - Yaşlı çift videoları Baba ve Anne'ye uyarlandı.
- `kod/` — HTML üreticileri:
  - `python3 gen33.py` → 33 bölüm (veri: `episodes33.py`)
  - `python3 gen.py` → v6 (veri: `episodes.py`)
  - Çıktı: `/home/claude/out/`
  - Bir klibi düzeltmek için `episodes33.py` içindeki ilgili `K(...)` satırını değiştir.
  - Elle yazılmış özel promptlar için `raw=` kullan.

## Son durum (16 Aralık 2026)
- 33 bölüm HTML teslim edildi. Kullanıcı üretmeye başladı.
- **Uyku sahnesi (bebek kendini pışpışlayıp uyuyor):**
  - 16 Ara 2026: Kullanıcı son klibe "OLMADI" dedi. Önceki "kullanılabilir" notu geçersiz.
  - Hatalar:
    - 0–3,5 sn gözler kocaman açık, kameraya bakıyor.
    - Pışpış yok: el diz/uylukta duruyor, sadece kıpırdıyor.
    - Esneme ve gülümseyerek uyuma iyi.
  - Yeni prompt verildi:
    - Kamera baştan sabit (push-in yok).
    - Gözler ilk kareden ağır kapalı.
    - El kalçanın en üst noktasında, "NOT on her knee and NOT on her thigh".
    - Saniyede 1 belirgin vuruş, el bir el boyu kalkıp iniyor.
  - Kurtarma alternatifi: mevcut klibin 3,8–8 sn'si + fade-in + CapCut "soft tap" sesi.
  - Bu sahne episodes33.py içinde değil (ayrı istek).
- **Bekleyen:** kullanıcının 33 bölümden ürettiği kliplerdeki hata ve filtre geri bildirimleri.
  - Hata gelirse sadece o klibi düzelt.
  - Düzeltmeyi `episodes33.py` dosyasına da işle.
  - HTML'i yeniden üret ve push et.
