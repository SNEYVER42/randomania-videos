"""Her tür için farklı açıklama havuzları; {w} kazanan, {n} sayı vb. yoksa düz metin."""
import random
POOL = {
 "battle": ["Takımını şimdi seç, sonra izle. Değiştirmek yok 😏", "Çarpışan top rakibini kendi rengine boyuyor 🎨 Kim hayatta kalır?",
            "Baştaki lider her zaman kazanmaz 👀 Sonuna kadar izle", "Yıldızı kapan büyüyor ⭐ Senin takımın şanslı mı?",
            "Arena daralınca işler değişiyor 🔥 Tahminini yaz", "Sadece bir renk kalacak. Seninki hangisi? 👇"],
 "rings": ["Tek top, dönen halkalar 🌀 Kaç saniyede kaçar?", "Her halka kırılınca bir adım daha yakın 🔓 Başarabilecek mi?",
           "Boşluğu yakalamak göründüğü kadar kolay değil 😮‍💨 Tahminin?", "Kaçabilir mi, yoksa içeride mi kalır? Yorumla 👇"],
 "split": ["Kaçan her top ikiye bölünüyor 🤯 Sonunda kaç top kalır?", "Bir top ile başladı... sonra kontrolden çıktı 😳",
           "Kaos sayacı çalışıyor 📈 Bir sayı tahmin et 👇"],
 "race": ["Bilyeni şimdi seç 🏁 Değiştirmek yasak!", "Öndeki her zaman kazanmaz 👀 Kim birinci?", "Çiviler, tamponlar, dönen çubuklar... Kim önce iner?",
          "Fotofiniş olabilir 📸 Tahminini yaz"],
 "survival": ["Toplardaki sayılar can ❤️ Kim son kalır?", "Büyük olan mı güçlü, hızlı olan mı? 🤔", "Dikenlere dikkat 🔺 Savaşçını seç",
              "Tek kazanan çıkacak ⚔️ Senin favorin kim?"],
 "territory": ["Toplar rakip bölgeyi boyuyor 🟥🟦 Süre bitince kim önde?", "Yarıda gelen sürpriz her şeyi değiştirebilir 👀", "Bölgeni seç, sonuna kadar izle ⏱️"],
 "grow": ["Her zıplamada biraz büyüyor 🎵 Kaç zıplamada doldurur?", "Sesi aç 🔊 Her zıplama yeni bir nota", "Sonunu tahmin et: kaç zıplama? 👇"],
 "trail": ["Her çarpma yeni bir ip 🧵 Sonunda neye benzeyecek?", "Rastgele zıplamalardan çıkan sanat 🎨 Ne görüyorsun?", "Bu desen nasıl bitecek? Yorumla 👇"],
 "bricks": ["Süre yetecek mi? ⏱️ Tahminin?", "+2 halkaları yakalayınca işler hızlanıyor 🚀", "Son tuğla hep en zoru 😤 Temizler mi?"],
}
def pick(kind, seed, base):
    p = POOL.get(kind)
    if not p: return base
    first = base.split("\n")[0]
    return first + "\n" + random.Random(seed * 7).choice(p)
