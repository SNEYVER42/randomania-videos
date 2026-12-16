def cover(l1, l2, c1, c2, scene, refs):
    return (f"Create ONE vertical 9:16 Instagram Reels cover image (1080x1920) in glossy 3D Pixar/Disney animation style.\n\n"
            f"CHARACTERS: Use the uploaded reference images as EXACT identity: {refs}. Keep their exact faces, hair and outfits; render everyone in the same 3D Pixar style "
            f"(the baby reference is a photo — convert her to 3D Pixar but keep her face, golden-light-brown curls, two yellow hair clips, cream knit cardigan, coral-peach bodysuit). "
            f"Sizes: Baba 190 cm, big burly broad bear-like man; Anne 152 cm petite (her head reaches his chest); baby 50 cm, tiny.\n\n"
            f"TITLE (top ~30% of the image): huge chunky 3D cartoon bubble letters in two centered lines — line 1: \"{l1}\" in {c1}; line 2: \"{l2}\" in {c2}. "
            f"Thick dark-navy outline, white inner rim, glossy highlights, soft drop shadow, slightly playful tilt. Spell EXACTLY as written with Turkish letters (Ç Ğ İ I Ö Ş Ü). "
            f"No other text, no typos, no extra words, no logo, no watermark.\n\n"
            f"SCENE (lower ~70%): {scene} Big exaggerated expressive Pixar faces, warm cinematic lighting, cozy detailed blurred background, faces large and readable on a phone, "
            f"nothing important hidden behind the title.\n\nOutput: one high-resolution PNG.")

EPS = []

# ---------------- B1 ----------------
EPS.append(dict(n=1, title="BABASINI ÖPÜCÜKLE AĞLATAN MİNİK KIZ", src="2.mp4", meta="Orijinal 16 sn · 2 klip (8+8) · Duygusal · tek mekân",
 capcut="K1 + K2'yi direkt birleştir (16 sn). Arkaya yumuşak duygusal piyano, K2'de baba ağlarken hafif yükselsin.",
 cover_text="BABAM AĞLADI 🥹", cover_refs="baba.jpeg, cocuk.jpeg",
 cover=cover("BABAM", "AĞLADI", "warm yellow-to-orange gradient", "bright teal-to-aqua gradient",
   "Tight close-up on the sofa: big bearded Baba holds the tiny baby girl; she holds his bearded cheeks with her tiny hands and gives him a playful toddler peck on the cheek (small sparkle hearts float around), while a single shiny tear rolls from his glistening eyes and he smiles, totally melted.",
   "baba.jpeg = Baba, cocuk.jpeg = baby girl"),
 caption="Kocaman bir adamı saniyeler içinde eriten o minicik öpücük… 🥹💋\n\nKız babası olmak böyle bir şey. Bu videoyu bir babaya gönder 👇\n\n#evinsesi #babakız #kızbabası #duygusal #aile #animasyon",
 clips=[
  dict(t="Yanakları tutma, öpücük ve babanın gözlerinin dolması", loc="Akşam sıcak ışıklı salon, gri kanepe (yakın plan)", mode="new",
   chars=["baba", "cocuk"], ref="0–8 sn: kız yanakları tutar, öper, alnına dokunur, baba duygulanır",
   tr="Baba kanepede kızını kucağında tutuyor. Kız iki eliyle sakallı yanaklarını pıt pıt okşar, yanağına minik bir 'muah' öpücüğü kondurup hemen geri çekilip kıkırdar; babanın gözleri dolar, kız minik eliyle alnını okşar.",
   mood="wholesome, joyful family moment between a father and his baby daughter, told through cheerful faces and baby giggles.",
   cextra="FAMILY-SAFE: an innocent everyday family moment — a toddler's quick playful peck on her father's bearded cheek, exactly like in any family cartoon; nothing else.",
   env="Cozy living room at warm golden evening, softly blurred beige wall and grey fabric sofa. Friendly medium close-up: Baba's big bearded face in 3/4 view on SCREEN LEFT, tiny Cocuk sitting in his huge arm on SCREEN RIGHT, facing him.",
   cam="Anchored medium close-up (both faces clearly visible), only a gentle breathing drift. No zoom jumps.",
   sfx="soft happy baby coos, one cheerful cartoon 'muah' sound, tiny giggles, one soft warm chuckle from Baba, quiet room ambience. Baba stays silent, mouth closed",
   gaze="Cocuk looks up straight into Baba's eyes with sparkling joy; Baba looks down lovingly into her eyes.",
   move="Baba stays seated holding Cocuk in his arm the whole clip; only Cocuk's head, arms and hands move. Baba only moves his face slightly.",
   beats=[("0.00–2.40 s", "Cocuk presses both tiny hands on Baba's bearded cheeks, looks up with huge sparkling blue-green eyes and coos happily. Baba smiles softly, mouth closed."),
          ("2.40–4.40 s", "Cocuk gives Baba a quick playful toddler peck on his bearded cheek ('muah!') and immediately pulls back laughing; Baba chuckles in surprise."),
          ("4.40–6.20 s", "She pulls back giggling, pats his beard with both hands; Baba's brows lift, his eyes start to glisten with happy tears."),
          ("6.20–7.50 s", "Cocuk gently pats his forehead with one tiny hand; Baba closes his eyes for a moment, deeply moved, a tender trembling smile.")],
   end="7.50"),
  dict(t="Gözyaşı, kıkırdama, kızın da gözleri dolar ve yanak yanağa", loc="Aynı salon yakın plan (K1 devamı)", mode="ext", **{"from": "B1-K1"},
   chars=["baba", "cocuk"], ref="8–16 sn: tekrar öpücük, babadan yaş akar, kız güler sonra o da duygulanır, alın alına",
   tr="Kız bir minik 'muah' öpücüğü daha verir; babanın yanağından mutluluk yaşı süzülür. Kız güler, minik eliyle yaşı siler, sonra başını babasının omzuna yaslar, ikisi gözlerini kapatır.",
   cextra="FAMILY-SAFE: an innocent everyday family moment — a toddler's quick playful peck on her father's bearded cheek, exactly like in any family cartoon; nothing else.",
   env="Same medium close-up: Baba on SCREEN LEFT, Cocuk in his arm on SCREEN RIGHT.",
   cam="Same anchored medium close-up, gentle breathing drift only.",
   sfx="one cheerful cartoon 'muah' sound, a joyful baby giggle, a soft contented baby sigh. Baba silent, mouth closed",
   gaze="Cocuk looks lovingly at Baba's face, then she rests her head on his shoulder and both close their eyes.",
   move="Baba stays seated holding her in the same arm; Cocuk only leans her head and hands toward his face.",
   beats=[("0.00–2.00 s", "Cocuk gives one more quick playful toddler peck on his bearded cheek ('muah!') and pulls back giggling; Baba smiles with glistening eyes."),
          ("2.00–4.20 s", "A shiny tear rolls down Baba's bearded cheek while he smiles; Cocuk sees it and bursts into a happy squeezed-eye giggle, patting his beard."),
          ("4.20–6.00 s", "Her expression softens; she wipes the tear from his cheek with her tiny hand and smiles sweetly at him."),
          ("6.00–7.50 s", "She rests her head on his big shoulder in a cozy family hug; both close their eyes, smiling peacefully.")],
   end="7.50"),
 ]))

# ---------------- B2 ----------------
EPS.append(dict(n=2, title="DEV BABANIN SAÇ TOPLAMASI", src="3.mp4", meta="Orijinal 16 sn (yatay) · 2 klip (8+8) · Duygusal · tek mekân",
 capcut="K1 + K2 direkt birleştir (16 sn). Sıcak piyano; kız aynada kendini görünce müzik yükselsin.",
 note="Orijinal 16:9 yatay ve içinde kesmeler var. Reels için 9:16 dikey ve kesmesiz tek plan yazıldı; sahne sırası aynı (tokayla yakın plan → geri açılış → ayna → sarılma).",
 cover_text="DEV ELLER MİNİK TOKA 🎀", cover_refs="baba.jpeg, cocuk.jpeg",
 cover=cover("DEV ELLER", "MİNİK TOKA", "bright pink-to-magenta gradient", "sunny yellow-to-orange gradient",
   "Wooden kitchen table in morning sun: huge burly Baba concentrates hard, tongue slightly out, tying a tiny magenta scrunchie on the baby's pigtail with his enormous fingers; the baby sits on a wooden chair holding a small silver hand mirror, grinning at her two new pigtails.",
   "baba.jpeg = Baba, cocuk.jpeg = baby girl"),
 caption="Kocaman elleriyle o minicik tokayı takmaya çalışması… 🥹🎀\n\nKızı için her şeyi öğrenen dev yürekli babalara gelsin 🤍 Senin baban saçını yapabiliyor muydu? 👇\n\n#evinsesi #babakız #kızbabası #duygusal #animasyon",
 clips=[
  dict(t="Dev ellerle minik toka → geri açılış → el aynasını alma", loc="Sabah güneşli ahşap mutfak masası", mode="new",
   chars=["baba", "cocuk"], ref="0–8 sn: elde pembe tarak/toka yakın plan → geniş plan, iki kuyruk biter, baba aynayı alır",
   tr="Yakın plan: babanın kocaman parmakları minik pembe tarak ve tokayla kızın kuyruğunu bağlıyor. Kamera akıcı geri açılır: dev baba sandalyede, kız yanındaki ahşap sandalyede. Bitirir, masadan küçük gümüş el aynasını alır.",
   mood="tender, funny contrast between giant strength and delicate care.",
   env="Warm morning kitchen with soft window light, wooden kitchen table, wooden chairs, a toaster on the counter behind. On the table: tiny magenta hair ties and a small round silver hand mirror. Baba sits on a wooden chair on SCREEN LEFT, leaning over; Cocuk sits upright on a tall wooden chair on SCREEN RIGHT, facing right, her back toward Baba.",
   cam="Start in a tight close-up of Baba's huge fingers holding a tiny magenta comb and wrapping a tiny magenta scrunchie around Cocuk's small curly pigtail. At 2.20 s the camera pulls back smoothly at normal speed in one continuous move to a medium-wide shot showing both characters and the table, then holds steady.",
   sfx="soft comb brushing, a tiny elastic snap, light wooden tap, quiet kitchen ambience",
   gaze="Baba looks down at her hair with proud focused concentration; Cocuk sits calmly looking forward, then glances at the mirror.",
   move="Both stay seated in their chairs the whole clip; only Baba's upper body, arms and hands move. Cocuk only moves her head slightly.",
   beats=[("0.00–2.20 s", "Close-up: Baba's enormous fingers carefully wrap the tiny magenta scrunchie on her second little pigtail with comic delicacy."),
          ("2.20–4.80 s", "Camera pulls back: Baba finishes, admires his work with a proud bearded grin; Cocuk now has two cute small pigtails with magenta scrunchies (her yellow clips stay)."),
          ("4.80–7.50 s", "Baba sets the tiny comb down on the table, picks up the small silver hand mirror with his huge hand and raises it in front of Cocuk.")],
   end="7.50"),
  dict(t="Aynada kendini görme, çak ve yandan sarılma", loc="Aynı mutfak masası (K1 devamı)", mode="ext", **{"from": "B2-K1"},
   chars=["baba", "cocuk"], ref="8–16 sn: aynada kendini görür, mutlu; baba aynayı bırakır, sarılma (filtre nedeniyle neşeli yandan sarılmaya çevrildi)",
   tr="Baba aynayı tutar, kız iki kuyruğunu görüp şaşırır ve sevinçle alkışlar. Baba aynayı masaya bırakır, kızla minik bir 'çak' yapar, sonra tek koluyla yandan sarılır; ikisi aynaya dönüp kahkaha atar.",
   mood="cheerful, funny, wholesome family moment — pure happy everyday kitchen fun.",
   cextra="FAMILY-SAFE: an ordinary cheerful father-and-toddler moment at the breakfast table, fully dressed, bright daylight, playful and comedic.",
   env="Same bright kitchen table, Baba seated on SCREEN LEFT holding the silver hand mirror in front of Cocuk on SCREEN RIGHT.",
   cam="Same medium-wide framing, steady; only a very gentle natural drift. Normal speed.",
   sfx="a surprised happy baby 'ooh', tiny clapping, a light high-five pat, cheerful laughter",
   gaze="Cocuk looks into the mirror, then up at Baba laughing; Baba watches her reaction with a big proud grin.",
   move="Both stay in their chairs. Baba only moves his arms; Cocuk only moves her arms and turns her head.",
   beats=[("0.00–2.60 s", "Cocuk looks into the mirror at her two little pigtails, her eyes go wide with surprise, then she claps her tiny hands happily."),
          ("2.60–4.60 s", "Baba sets the mirror down on the table and holds up his huge palm; Cocuk gives it a tiny high-five, both laughing."),
          ("4.60–7.50 s", "Baba puts one big arm around her shoulders in a quick cheerful side hug; both turn toward the mirror and laugh happily.")],
   end="7.50"),
 ]))

# ---------------- B3 ----------------
ANNEANNE_REF = ("Create a full-body character reference of an elderly Turkish grandmother in glossy 3D Pixar/Disney style, vertical 9:16, plain warm beige studio background, standing front view, gentle smile. "
  "About 150 cm, short, soft and round. Round kind face, gentle wrinkles, rosy cheeks, warm brown eyes, cream headscarf with small brown floral dots loosely tied showing a little grey hair at the front, "
  "plum-purple knit cardigan over a cream blouse, long dark-brown skirt, soft brown house slippers. Same rendering style as the uploaded anne.jpeg and baba.jpeg. No text. Save as anneanne.jpeg.")
EPS.append(dict(n=3, title="YORGUN ANNEYİ KURTARAN ANNEANNE", src="4.mp4", meta="Orijinal 22.6 sn · 5 klip (5×8) · Duygusal · çok mekân",
 capcut="Toplam 40 sn çıkar; orijinal 22 sn temposu için: K1 tam (8), K2 ilk 4 sn + son 2 sn, K3 ilk 4 sn, K4 6 sn, K5 tam. Geçişlerde yumuşak çapraz geçiş. Sıcak duygusal piyano.",
 note="Bu bölüm eski HTML'de yoktu. Anneannenin referans görseli yok — istersen aşağıdaki EK REFERANS promptuyla Gemini'de anneanne.jpeg üret; anneannenin olduğu YENİ ÜRETİM kliplerinde diğer görsellerle birlikte yükle. Üretmezsen prompt anneanneyi yazıyla birebir tarif ediyor. Blok oyunu kısalık için çıkarıldı; çorba K5'e taşındı.",
 cover_text="ANNEANNE YETİŞTİ 🤍", cover_refs="anne.jpeg, cocuk.jpeg (+ anneanne.jpeg ürettiysen)",
 cover=cover("ANNEANNE", "YETİŞTİ", "warm yellow-to-orange gradient", "soft pink-to-rose gradient",
   "At a sunny vine-covered veranda door of a traditional Turkish house: exhausted petite Anne with dark circles holds the baby and a big diaper bag; a kind round elderly grandmother in a cream floral headscarf and plum cardigan opens the door with open arms and a huge loving smile, the baby reaching toward her happily.",
   "anne.jpeg = Anne, cocuk.jpeg = baby girl (and anneanne.jpeg = grandmother if uploaded)"),
 caption="Uykusuz gecelerden sonra tek bir kapı var… Annenin kapısı. 🥹🤍\n\nAnneannesiyle büyüyen çocuklar çok şanslı. Anneanneni etiketle 👇\n\n#evinsesi #anneanne #anne #bebek #duygusal #aile #animasyon",
 refs=[dict(id="ref-anneanne", t="Anneanne karakter görseli (anneanne.jpeg)", p=ANNEANNE_REF)],
 clips=[
  dict(t="Bitkin anne kapıda, anneanne bebeği kucağına alır", loc="Güneşli asmalı ahşap veranda, evin ahşap kapısı", mode="new",
   chars=["anne", "cocuk", "anneanne"], ref="0–6 sn: kapı çalınır, açılır, anneanne bebeği alır, anne bitkin",
   tr="Gözaltları morarmış yorgun anne, kucağında bebek ve omzunda kocaman bebek çantasıyla kapıyı çalar. Anneanne kapıyı açar, sevgiyle bebeği kucağına alır, öper; anne rahatlayıp gözleri dolarak gülümser.",
   mood="tender relief — an exhausted young mother finally gets help from her own mother.",
   env="Sunny afternoon at the front of a traditional Turkish house: a vine-covered wooden veranda with railings, potted pink geraniums, an old wall lamp, and a dark-brown wooden front door with a small blue evil-eye bead. Anne stands at the door on SCREEN LEFT holding Cocuk on her hip, a big mint-green diaper bag on her shoulder. Anne looks exhausted: tired droopy eyes with soft dark circles, a few loose hair strands.",
   cam="Steady medium shot from the veranda; one gentle natural push-in toward the doorway between 2.00 and 4.00 s, then hold.",
   sfx="a doorbell ding-dong, the wooden door creaking open, birds chirping, a happy baby coo",
   gaze="Anne looks at the door, then at Anneanne with tired teary relief; Anneanne looks lovingly at the baby, then warmly at Anne.",
   move="Anne stays on the doormat on SCREEN LEFT; Anneanne steps only one step out of the doorway on SCREEN RIGHT. Only arms move to hand over the baby.",
   beats=[("0.00–2.00 s", "Anne presses the doorbell, swaying slightly from exhaustion, eyes half-closed."),
          ("2.00–3.60 s", "The door opens; Anneanne appears in the doorway on SCREEN RIGHT with a huge warm smile."),
          ("3.60–5.80 s", "Anneanne gently takes Cocuk from Anne's arms into her own and cuddles her; Cocuk coos happily."),
          ("5.80–7.50 s", "Anneanne strokes Anne's arm with her free hand; Anne's eyes fill with relieved tears and she gives a tired grateful smile.")],
   end="7.50"),
  dict(t="Anne yatağa yığılıp uyur, anneanne üstünü örter", loc="Güneşli yatak odası, dantelli komodin, desenli halı", mode="new",
   chars=["anne", "anneanne"], ref="6–8 sn + 15–17 sn: anne yatağa oturup uyuyakalır; geniş planda anneanne örter",
   tr="Anne yatağın kenarına oturur, başı düşer ve yan tarafa devrilip anında uyur. Anneanne sessizce girip krem battaniyeyi üstüne örter.",
   env="Bright cozy Turkish bedroom: single wooden bed with white sheets and a cream knit blanket folded at the foot, wooden nightstand with lace runner, a small lamp and a copper vase with pink flowers, sheer white curtains with warm sunlight, a framed tulip tile picture, red patterned rug. Anne sits on the edge of the bed in the center.",
   cam="Static medium-wide shot, tripod, no movement, whole bed visible.",
   sfx="soft mattress creak, a long tired exhale, gentle fabric rustle, quiet afternoon ambience",
   gaze="Anne's heavy eyes close; Anneanne looks down tenderly at her sleeping daughter.",
   move="Anne only sits and then tips sideways onto the pillow on the same bed. Anneanne enters from SCREEN LEFT, takes two steps to the bedside and stays there.",
   beats=[("0.00–2.60 s", "Anne sits on the bed edge, shoulders slumped, rubs her eyes, head nodding."),
          ("2.60–4.40 s", "She tips over sideways onto the pillow, instantly asleep, legs pulled up onto the bed."),
          ("4.40–7.50 s", "Anneanne walks in from SCREEN LEFT and gently pulls the cream blanket over Anne up to her shoulder, smiling tenderly.")],
   end="7.50"),
  dict(t="Banyo sonrası kapüşonlu havluyla kurulama", loc="Krem çinili banyo, tabure", mode="new",
   chars=["cocuk", "anneanne"], ref="8–11 sn: banyo sahnesi (filtre nedeniyle banyo sonrası havlu anına çevrildi)",
   tr="Bebek banyodan çıkmış, kocaman krem kapüşonlu havluya sarılı. Anneanne taburede onu kucağında tutup saçını havluyla nazikçe kurular; bebek keyifle gülümser, uykulu bakar.",
   env="Warm cream-tiled Turkish bathroom with a floral tile border, a window with soft light, a sink with brass taps and a small copper bowl on the counter. Anneanne sits on a low wooden stool on SCREEN LEFT holding Cocuk on her lap. Cocuk is FULLY wrapped in a big fluffy cream hooded towel from neck to toes (dressed-in-towel look, only her face and curls visible).",
   cam="Medium shot; one gentle natural push-in to a medium close-up of both faces (2.00–4.00 s), then hold.",
   sfx="soft towel rustle, happy baby giggles, a contented baby sigh",
   gaze="Cocuk looks up at Anneanne with big happy eyes; Anneanne smiles down at her.",
   cextra="FAMILY-SAFE: Cocuk stays completely wrapped in the hooded towel the whole clip.",
   move="Anneanne stays seated on the stool; Cocuk stays on her lap. Only hands and heads move.",
   beats=[("0.00–3.00 s", "Anneanne gently rubs Cocuk's damp curls with the towel hood; Cocuk squints and giggles."),
          ("3.00–5.40 s", "Anneanne lowers the hood; Cocuk's rosy face and fluffy curls peek out, she looks up and laughs."),
          ("5.40–7.50 s", "Anneanne cuddles the towel bundle against her chest, rocking gently; Cocuk yawns sleepily, smiling.")],
   end="7.50"),
  dict(t="Sedirde giydirme ve mama sandalyesinde besleme", loc="Güneşli salon: çiçekli sedir + beyaz mama sandalyesi", mode="new",
   chars=["cocuk", "anneanne"], ref="11–14 sn: sedirde yelek düğmeleme, mama sandalyesinde kaşıkla besleme",
   tr="Anneanne sedirde bebeğin krem örgü yeleğinin düğmelerini ilikler, sonra onu hemen yanındaki mama sandalyesine oturtup kaşıkla çorba yedirir; bebek mutlu.",
   env="Sunny Turkish living room: a low wooden sedir (bench sofa) with floral fabric and a folded towel, a white wooden high chair right next to it on SCREEN RIGHT, red patterned rug, lace curtains, wooden dining chairs behind, a small bowl of soup and a spoon on the high-chair tray. Cocuk now wears a cream knit vest over a white top and dusty-pink knit pants (fresh outfit after bath), same face, curls and yellow hair clips.",
   cam="Medium shot; one smooth lateral glide to the right at normal speed (2.80–3.60 s) following Cocuk from the sedir to the high chair, then hold.",
   sfx="soft knit rustle, a spoon clinking a bowl, happy baby 'mmm' sounds",
   gaze="Anneanne looks at Cocuk with loving focus; Cocuk looks at the buttons, then at the spoon, then up at Anneanne.",
   move="Anneanne stays seated low between the sedir and the high chair, only turning her upper body. Cocuk is lifted from the sedir straight into the adjacent high chair — no walking, no jumping.",
   beats=[("0.00–2.80 s", "On the sedir, Anneanne buttons the last button of Cocuk's cream knit vest and fixes her collar; Cocuk watches her fingers."),
          ("2.80–4.20 s", "Anneanne lifts her and sets her in the white high chair right beside the sedir."),
          ("4.20–7.50 s", "Anneanne blows on a spoonful of soup and feeds her; Cocuk opens wide, munches and kicks her feet happily.")],
   end="7.50"),
  dict(t="Uyanan anne masaya gelir, anneanneye sımsıkı sarılır", loc="Yemek odası: dantel örtülü kurulu masa", mode="new",
   chars=["anne", "cocuk", "anneanne"], ref="17–22 sn: masa kurulu, anne dinlenmiş gelir, anneanneye sarılır, bebek mama sandalyesinde",
   tr="Anneanne kurulu masaya çorba kasesini koyar, bebek mama sandalyesinde yemek yiyor. Dinlenmiş anne kapıdan girer, bu manzarayı görüp duygulanır, anneanneye gidip sımsıkı sarılır.",
   mood="deep gratitude and love between mother and daughter.",
   env="Warm Turkish dining room in late-afternoon light: lace curtains, framed tulip tile on the wall, red patterned rug, a doorway on SCREEN LEFT. The wooden dining table with a white lace tablecloth (soup bowls, bread basket, salad, tea glasses) stands in the BACKGROUND on SCREEN RIGHT, against the wall. Cocuk sits in her white high chair right behind the far end of the table. Anneanne stands IN FRONT of the table on SCREEN RIGHT, in the open floor space. The foreground floor between the doorway and Anneanne is completely open (nothing in Anne's path). FURNITURE LOCK — ABSOLUTE: the table, chairs and high chair are fixed to the floor: they NEVER move, slide, rotate, shift, stretch or change size or perspective in any frame.",
   cam="TRIPOD-LOCKED STATIC medium-wide shot for the ENTIRE clip: NO pan, NO tilt, NO zoom, NO push-in, NO dolly, NO arc. The room, table and high chair stay pixel-still; only the characters move.",
   sfx="a bowl set on wood, soft footsteps, a happy baby babble, an emotional exhale",
   gaze="Anne looks at the table and the baby with moved eyes, then at Anneanne; during the hug both close their eyes. Cocuk watches them, smiling.",
   move="Cocuk stays in the high chair behind the table. Anneanne stays in front of the table and only turns toward Anne. Anne walks from the doorway on SCREEN LEFT across the OPEN FOREGROUND FLOOR (in front of the table, never behind or through it) to Anneanne. Nobody touches or bumps the table.",
   beats=[("0.00–2.20 s", "Anneanne, standing in front of the table, sets a steaming bowl of soup down on it and steps back; Cocuk happily munches in the high chair."),
          ("2.20–4.40 s", "Anne, rested, appears in the doorway on SCREEN LEFT; she sees the set table and her happy baby, her eyes fill with tears, hand on her chest."),
          ("4.40–7.50 s", "Anne walks across the open floor to Anneanne and hugs her tightly in front of the table; Anneanne wraps her arms around her and strokes her back; both close their eyes. The table stays exactly where it was.")],
   end="7.50"),
 ]))

# ---------------- B4 ----------------
HEART="a big soft plush red heart-shaped cushion (about 45 cm wide)"
SAFE4="SYMBOLIC & FAMILY-SAFE: Baba and Anne are ADULT spouses (about 35 and 30 years old). The cartoon nails are a soft metaphor for harsh words and ONLY ever stick into the plush red heart cushion — NEVER into a person, clothes or skin. No violence, no injury, no physical contact during the argument."
EPS.append(dict(n=4, title="AĞIZDAN ÇIKAN ÇİVİLER (İZİ KALIR)", src="5.mp4", meta="Orijinal 30 sn · 4 klip (8+8+8+8) · Derin duygusal",
 capcut="K1 (8) + K2 (8) + K3 (8) + K4 (8) = 32 sn; orijinale yakın. K1'de sinirli mırıltıya boğuk 'GÜM' efekti, K2'den itibaren hüzünlü piyano.",
 note="Filtre nedeniyle çiviler annenin kazağına değil, göğsüne bastırdığı büyük kırmızı KALP YASTIĞA saplanıyor (anne = kalbi). Metafor aynı: çiviler çıkar ama kalpte delik kalır, yara bandı yapıştırılır. Kalp yastık 4 klipte de aynı.",
 cover_text="SÖZLER ÇİVİ GİBİ 💔", cover_refs="baba.jpeg, anne.jpeg",
 cover=cover("SÖZLER", "ÇİVİ GİBİ", "steel grey-to-silver gradient", "deep red-to-crimson gradient",
   "Kitchen in warm afternoon light: big burly Baba leans forward with a grumpy cartoon face; small grey cartoon nails float from his mouth and stick into a big plush red heart cushion that petite adult Anne holds against her chest; Anne looks down at the heart with teary eyes. Purely symbolic, no injury.",
   "baba.jpeg = Baba, anne.jpeg = Anne"),
 caption="Öfkeyle söylenen her söz bir çividir… Özür dileyip çıkarsan da kalpte izi kalır. 💔\n\nSevdiğinin kalbini kırmadan önce bir kez daha düşün. 🤍\n\n#evinsesi #evlilik #farkındalık #sözler #duygusal #animasyon",
 clips=[
  dict(t="Sinirli baba, sözler çivi olup kalp yastığa saplanır", loc="Öğleden sonra güneşli krem dolaplı mutfak", mode="new",
   chars=["baba", "anne"], ref="0–10 sn: baba sinirle söylenir, çiviler çıkar, saplanır; anne tek başına kalır",
   tr="Baba sinirle hızlı hızlı konuşur; her hecede ağzından TEK bir gri çivi 'pıt' diye çıkıp annenin göğsüne bastırdığı büyük kırmızı kalp yastığa saplanır. Anne kalbe bakar, gözleri dolar; baba arkasını dönüp çıkar.",
   mood="a gentle, poetic Pixar metaphor about hurtful words between two adult spouses.",
   cextra=SAFE4,
   env="Warm afternoon kitchen with cream cabinets, jars on the counter, a window with golden sunlight. Anne stands on SCREEN LEFT holding "+HEART+" against her chest with both arms; Baba stands on SCREEN RIGHT facing her.",
   cam="Steady medium shot of both in profile (0.00–4.20 s); then one smooth natural move to a frontal medium shot of Anne and the heart, then hold.",
   sfx="a muffled wordless grumbling argument sound (no intelligible words), soft cartoon 'tok-tok' as nails stick into the plush heart, footsteps leaving, then quiet",
   gaze="Baba frowns at Anne while grumbling; Anne looks at him, then down at the heart cushion with sad teary eyes.",
   move="Anne stays in place holding the heart. Baba stays in place, then turns away and walks out of frame to SCREEN RIGHT after 4.20 s.",
   beats=[("0.00–2.00 s", "Baba grumbles in frustration with an exaggerated grumpy cartoon face (muffled, no words); Anne hugs the red heart cushion."),
          ("2.00–4.20 s", "With each grumble a few small grey cartoon nails float out of his mouth and stick neatly into the plush red heart — only the heart."),
          ("4.20–5.80 s", "Frontal on Anne: she looks down at the heart full of nails, her eyes fill with tears. Baba turns away and walks out SCREEN RIGHT."),
          ("5.80–7.50 s", "Anne stands alone in the sunny kitchen holding the nailed heart, a single tear rolling down her cheek.")],
   end="7.50"),
  dict(t="Çivili kalbi taşıyarak sessizce ev işi", loc="Gün batımı ışıklı yatak odası, açık ahşap dolap", mode="new",
   chars=["anne"], ref="10–17 sn: dolaptan kıyafet alıp katlar, yatağı düzeltir, durup aşağı bakar",
   tr="Anne çivili kalp yastığı koltuğunun altına sıkıştırmış, dolaptan krem kazak alıp katlar, yatağı düzeltir; sonra durur, kalbe bakıp hüzünlenir.",
   mood="quiet, heavy loneliness of an adult wife.",
   cextra="Anne is an ADULT woman about 30 years old. The nails are only in the plush red heart cushion — symbolic, no injury.",
   env="Bedroom in warm sunset light: an open wooden wardrobe full of folded clothes on SCREEN LEFT, a bed with grey sheets on SCREEN RIGHT, a framed picture on the wall. Anne carries "+HEART+" full of small grey cartoon nails tucked under one arm.",
   cam="Medium shot at the wardrobe; one smooth lateral glide to the right at normal walking speed following Anne to the bed (2.60–4.00 s); then a natural push-in to a medium close-up of her face and the heart (5.20–7.50 s).",
   sfx="soft fabric rustle, light footsteps, a quiet sad sigh",
   gaze="Anne looks at her chores, then down at the nailed heart with glistening sad eyes.",
   move="Anne takes the sweater from the wardrobe, walks three steps to the bed and stays there.",
   beats=[("0.00–2.60 s", "At the open wardrobe Anne takes out a cream sweater and folds it with one hand, the nailed heart under her other arm."),
          ("2.60–5.20 s", "She walks to the bed, lays the sweater down and smooths the sheet."),
          ("5.20–7.50 s", "She sits the heart cushion on her lap on the bed edge and stares at its nails with glistening sad eyes.")],
   end="7.50"),
  dict(t="Pişman baba çivileri kalpten tek tek söker", loc="Akşam sıcak loş mutfak lavabosu", mode="new",
   chars=["anne", "baba"], ref="17–22 sn: anne lavaboda, baba gelir, çivileri tek tek çeker, delikler kalır",
   tr="Kalp yastık lavabonun yanındaki tezgâhta duruyor, anne tabak yıkıyor. Pişman baba gelir, kalbi alır ve çivileri tek tek söker; her çivinin yerinde küçük koyu delik kalır.",
   mood="quiet remorse and lingering marks.",
   cextra="Baba and Anne are ADULT spouses (about 35 and 30 years old). The nails are only in the plush heart cushion — symbolic.",
   env="Warm dim evening kitchen sink with chrome taps and a white floral plate; on the counter right next to Anne lies "+HEART+" full of small grey cartoon nails. Behind them an open doorway and kitchen cabinets with soft bokeh lights. Baba is in the background doorway at the start.",
   cam="Medium shot from across the sink (0.00–2.60 s); then a smooth natural push-in to a medium close-up of Baba's hands and the heart, then hold.",
   sfx="soft running tap water, gentle footsteps, tiny clinks as nails are pulled out",
   gaze="Baba looks down at the heart with deeply guilty, regretful eyes; Anne keeps her sad eyes lowered to the sink.",
   move="Anne stays at the sink. Baba walks from the doorway and stops beside her at the counter, then only his arms and hands move.",
   beats=[("0.00–2.60 s", "Anne silently washes a plate. Baba walks in from the doorway with heavy regretful brows and stops beside her."),
          ("2.60–7.50 s", "Baba picks up the heart cushion and pulls the nails out one by one with his big fingers; each removed nail leaves a small dark hole in the red heart. Anne glances at it, then looks down.")],
   end="7.50"),
  dict(t="Kalbe yara bandı ve arkadan sarılma (final)", loc="Aynı lavabo (K3 devamı)", mode="ext", **{"from": "B4-K3"},
   chars=["anne", "baba"], ref="22–30 sn: yara bantları, sarılma, anne gözyaşı (yakın plan final)",
   tr="Baba kalbin deliklerine küçük yara bantları yapıştırıp kalbi anneye uzatır; anne kalbi göğsüne bastırır, baba arkadan sarılır. Anne affetmiş ama izler duruyor: tek damla yaş.",
   cextra="Baba and Anne are ADULT spouses; a gentle apology between husband and wife.",
   env="Same sink. All nails are out of the red heart cushion; small dark holes remain in it.",
   cam="Same framing; one smooth natural push-in to a close-up of both faces and the heart for the final 2 seconds.",
   sfx="soft fabric rustle, a quiet apologetic exhale",
   gaze="Baba looks at Anne with remorse, then closes his eyes; Anne looks at the heart, then closes her eyes as a tear rolls.",
   move="Both stay at the sink; Baba only moves his arms to place the bandages, hand over the heart and hug her from behind.",
   beats=[("0.00–2.60 s", "Baba gently presses two small beige adhesive bandages over holes in the red heart cushion."),
          ("2.60–4.60 s", "He hands the heart to Anne; she holds it against her chest."),
          ("4.60–7.50 s", "Baba wraps his big arms around her from behind and rests his bearded cheek on her head; close-up: Anne looks at the bandaged heart, a single tear rolls as she closes her eyes — forgiven, but the marks remain.")],
   end="7.50"),
 ]))

EPS[-1]['clips'][0]['raw']='Environment: A poetic Pixar-style metaphor about unkind words in a marriage. A married couple in their thirties, Baba and Anne, stand in a warm sunny kitchen with cream cabinets and a window with golden afternoon light. Anne stands on SCREEN LEFT holding a big soft plush red heart-shaped cushion in her arms; Baba stands on SCREEN RIGHT facing her. 3D Pixar/Disney animated feature style, warm cinematic lighting, vertical 9:16. No text, no subtitles, no watermark.\n\nCamera movement: One continuous take, no cuts. Steady medium shot of both in profile; at 4.60 s the camera smoothly moves to a frontal medium shot of Anne and the heart, then holds. Natural real-time speed, no slow motion, no jumps.\n\nDialogue pacing: No real words, no music. Only sound effects: a loud muffled cartoon "blah-blah-blah" grumbling in quick syllables, a cartoon steam puff, a crisp little "pit!" pop for EACH single nail leaving his mouth and a soft "tok" as each one sticks into the plush heart, heavy footsteps walking away, then sudden quiet. Final 0.5 seconds quiet.\n\nHeight rule: Baba (baba.jpeg) is a tall, big, broad-shouldered grown man. Anne (anne.jpeg) is a grown woman, his wife, a little shorter than him. Both stay the same size the whole clip.\n\nCharacters: Upload baba.jpeg and anne.jpeg as visual character references. Baba: short light-brown hair, full light-brown beard, olive-green henley, dark jeans, brown boots. Anne: long wavy chestnut-brown hair with a cream bow, gold hoop earrings, mustard cable-knit sweater, cream pants. Keep exact faces and outfits. The grey cartoon nails are a symbolic metaphor for unkind words: they come out ONE AT A TIME like spoken words, and only stick into the plush red heart cushion, never into a person. No physical contact. Baba stays in place, then turns and stomps out to SCREEN RIGHT after 4.60 s. Anne stays in place.\n\nGaze: Baba looks straight at Anne the whole time he talks; Anne looks up at him in shock, then down at the heart. Nobody looks into the camera.\n\nTiming and dialogue: One continuous take, no words:\n- 0.00–0.80 s: Baba leans toward Anne with a big exaggerated cartoon temper: eyebrows slammed down, little puffs of cartoon steam from his ears, waving one big hand. Anne flinches, eyes wide.\n- 0.80–4.60 s: Baba TALKS fast and grumpily: his mouth opens and closes rapidly in short talking syllables, lips and jaw moving like fast speech. With EACH syllable exactly ONE small grey cartoon nail pops out of his mouth — "pit!" — flies across the gap and sticks into the plush red heart — "tok". Pop, pop, pop, about two nails per second, one after another, like words leaving his mouth. NEVER a continuous stream, NEVER pouring, NEVER spewing or vomiting. The heart slowly fills with nails; Anne\'s chin trembles, her big eyes fill with tears.\n- 4.60–5.80 s: Baba huffs, turns sharply and stomps out SCREEN RIGHT. Frontal on Anne: she looks down at the heart bristling with nails, tears running down her cheeks.\n- 5.80–7.50 s: Anne stands alone in the sunny kitchen hugging the nail-covered heart, lips pressed together, crying silently.\n- 7.50–8.00 s: Hold still and quiet. End at 8.00 seconds.'
EPS[-1]['clips'][1]['raw']='Environment: A quiet, sad Pixar-style moment in a marriage. A bedroom in warm golden sunset light: an open wooden wardrobe with folded clothes on SCREEN LEFT, a neatly made bed with grey sheets on SCREEN RIGHT, a framed picture on the wall. Anne, a grown woman in her thirties, carries the big soft plush red heart-shaped cushion that is covered with small grey cartoon nails, tucked under one arm. 3D Pixar/Disney animated feature style, warm cinematic lighting, vertical 9:16. No text, no subtitles, no watermark.\n\nCamera movement: One continuous take, no cuts. Medium shot at the wardrobe; the camera glides smoothly to the right at normal walking speed following Anne to the bed (2.60–4.00 s), then a gentle push-in to a medium close-up of her face and the heart (5.20–7.50 s). Natural real-time speed, no slow motion, no jumps.\n\nDialogue pacing: No spoken words, no music. Only sound effects: soft fabric rustle, light footsteps, one quiet sad sigh. Final 0.5 seconds quiet.\n\nHeight rule: Anne (anne.jpeg) is a grown woman, 152 cm, normal adult proportions. She stays the same size the whole clip.\n\nCharacters: Upload anne.jpeg as a visual character reference. Anne: long wavy chestnut-brown hair with a cream bow, gold hoop earrings, mustard cable-knit sweater, cream pants. Keep her exact face and outfit. Only Anne is in the room. The grey cartoon nails are a symbolic metaphor for unkind words and stay only in the plush red heart cushion. Anne walks from the wardrobe to the bed and stays there.\n\nGaze: Anne looks at her chores, then down at the nail-covered heart with sad glistening eyes. She never looks into the camera.\n\nTiming and dialogue: One continuous take, no words:\n- 0.00–2.60 s: At the open wardrobe Anne takes out a cream sweater and folds it with one hand, the nail-covered heart under her other arm, her face sad and quiet.\n- 2.60–5.20 s: She walks to the bed, lays the sweater down and smooths the sheet.\n- 5.20–7.50 s: She sits on the bed edge, places the heart on her lap and stares at its nails, eyes glistening, a tear on her cheek.\n- 7.50–8.00 s: Hold still and quiet. End at 8.00 seconds.'
EPS[-1]['clips'][2]['raw']='Environment: A quiet Pixar-style moment of regret in a marriage. A warm dim evening kitchen: a sink with chrome taps, a white floral plate, cabinets with soft bokeh lights, an open doorway behind. A married couple in their thirties: Anne stands at the sink washing a plate; right next to her on the counter lies the big soft plush red heart-shaped cushion covered with small grey cartoon nails. Baba is in the doorway in the background at the start. 3D Pixar/Disney animated feature style, warm cinematic lighting, vertical 9:16. No text, no subtitles, no watermark.\n\nCamera movement: One continuous take, no cuts. Steady medium shot from across the sink (0.00–2.60 s); then a smooth gentle push-in to a medium close-up of Baba\'s hands and the heart, then hold. Natural real-time speed, no slow motion, no jumps.\n\nDialogue pacing: No spoken words, no music. Only sound effects: soft running tap water, slow heavy footsteps, a tiny metallic "tink" for each nail pulled out. Final 0.5 seconds quiet.\n\nHeight rule: Baba (baba.jpeg) is a tall, big, broad-shouldered grown man. Anne (anne.jpeg) is a grown woman, his wife, a little shorter than him. Both stay the same size the whole clip.\n\nCharacters: Upload baba.jpeg and anne.jpeg as visual character references. Baba: short light-brown hair, full light-brown beard, olive-green henley, dark jeans, brown boots. Anne: long wavy chestnut-brown hair with a cream bow, gold hoop earrings, mustard cable-knit sweater, cream pants. Keep exact faces and outfits. The grey cartoon nails are a symbolic metaphor for unkind words and are only in the plush red heart cushion. Anne stays at the sink. Baba walks in from the doorway, stops beside her at the counter, then only his arms and hands move.\n\nGaze: Baba looks down at the heart with deeply sorry, regretful eyes, then at Anne; Anne keeps her sad eyes lowered to the sink, glancing once at the heart. Nobody looks into the camera.\n\nTiming and dialogue: One continuous take, no words:\n- 0.00–2.60 s: Anne silently washes a plate with a sad face. Baba walks in slowly from the doorway, shoulders low, eyebrows full of regret, and stops beside her.\n- 2.60–7.50 s: Baba picks up the heart cushion and carefully pulls the nails out one by one with his big fingers — tink, tink, tink. Every removed nail leaves a small dark hole in the red heart. He looks at the holes, then at Anne, ashamed. Anne glances at the heart, then looks down again.\n- 7.50–8.00 s: Hold still and quiet. End at 8.00 seconds.'
EPS[-1]['clips'][3]['raw']='Environment: EXTEND — continue seamlessly from the exact last frame of B4-K3: same kitchen sink, same evening light, same camera position, same people and props. All nails are now out of the plush red heart cushion; small dark holes remain in it. 3D Pixar/Disney animated feature style, warm cinematic lighting, vertical 9:16. No text, no subtitles, no watermark.\n\nCamera movement: One continuous take, no cuts. Same framing; a smooth gentle push-in to a close-up of both faces and the heart in the last 2.5 seconds. Natural real-time speed, no slow motion, no jumps.\n\nDialogue pacing: No spoken words, no music. Only sound effects: a soft sticky tape sound, soft fabric rustle, a quiet sorry exhale. Final 0.5 seconds quiet.\n\nHeight rule: Baba is a tall, big, broad-shouldered grown man; Anne is a grown woman, his wife, a little shorter than him. Both stay the same size the whole clip.\n\nCharacters: Baba and Anne, a married couple in their thirties, continue exactly as in the previous frame with the same faces and outfits (Baba: olive-green henley, light-brown beard; Anne: mustard cable-knit sweater, cream bow). Both stay at the sink; Baba only moves his arms to place the bandages, give her the heart and hug her from behind. Nobody walks away.\n\nGaze: Baba looks at Anne with sorrow, then closes his eyes; Anne looks down at the bandaged heart, then closes her eyes. Nobody looks into the camera.\n\nTiming and dialogue: One continuous take, no words:\n- 0.00–2.60 s: Baba gently presses two small beige adhesive bandages over holes in the red heart cushion.\n- 2.60–4.60 s: He hands the heart to Anne with a sorry look; she takes it and holds it against her chest.\n- 4.60–7.50 s: Baba wraps his big arms around her shoulders from behind and rests his bearded cheek on her head, eyes closed. Close-up: Anne looks at the bandaged heart; a single tear rolls down her cheek as she slowly closes her eyes — forgiven, but the marks remain.\n- 7.50–8.00 s: Hold still and quiet. End at 8.00 seconds.'

# ---------------- B5 ----------------
GROWN_REF = ("Create a full-body character reference in glossy 3D Pixar/Disney style, vertical 9:16, plain warm beige studio background: the baby girl from the uploaded cocuk.jpeg grown up to about 28 years old, 160 cm. "
  "Same face shape, big blue-green eyes and golden-light-brown wavy hair (shoulder length, half-up with a small yellow clip), soft yellow cardigan over a cream top, light jeans. "
  "Next to her: her two small children — a 4-year-old boy with brown hair in a red sweater and a 2-year-old girl with dark hair, a pink bow and a cream romper. No text. Save as buyuk_kiz.jpeg.")
EPS.append(dict(n=5, title="BAĞIRDIKÇA ÖRÜLEN TAŞ DUVAR", src="6.mp4", meta="Orijinal 20 sn · 3 klip (8+8+8) · Derin duygusal",
 capcut="24 sn çıkar; K2'nin ilk 1 sn'sini kırp → ~22 sn. Taş sesi + hüzünlü keman; final yakın planda müzik dursun.",
 note="Büyümüş kız + 2 torun için referans yok; K3 Uzat olduğu için görsel yüklenemez, prompt yazıyla tarif ediyor. EK REFERANS opsiyonel (kapak veya yeniden üretim gerekirse).",
 cover_text="BAĞIRDIKÇA DUVAR ÖRDÜM 🧱", cover_refs="anne.jpeg, cocuk.jpeg",
 cover=cover("BAĞIRDIKÇA", "DUVAR ÖRDÜM", "fiery orange-to-red gradient", "cold steel-blue gradient",
   "Dim blue child's room: petite adult Anne frowns and points, grumbling impatiently, with small stylized harmless cartoon flames above her hair; between her and the little sad toddler hugging a grey plush bunny, a dark grey stone wall rises; the baby's teary eyes peek through the last gap.",
   "anne.jpeg = Anne, cocuk.jpeg = baby girl"),
 caption="Çocuğumuza her bağırdığımızda aramıza bir taş koyuyoruz… Yıkmaya çalıştığımızda bazen yıllar geçmiş oluyor. 🧱💔\n\nBugün sesini değil, sevgini yükselt. 🤍\n\n#evinsesi #anneçocuk #ebeveynlik #farkındalık #duygusal #animasyon",
 refs=[dict(id="ref-buyuk", t="Büyümüş kız + 2 torun (opsiyonel)", p=GROWN_REF)],
 clips=[
  dict(t="Bağıran anne, aralarında yükselen taş duvar", loc="Loş mavi akşam ışıklı çocuk odası, parke zemin", mode="new",
   chars=["anne", "cocuk"], ref="0–7 sn: anne öfkeyle işaret edip bağırır (saçında alev), taşlar yükselir, son boşluktan bebeğin gözleri",
   tr="Anne öfkeyle öne eğilip parmağıyla işaret ederek bağırır, saçının üstünde çizgi film alevleri. Her bağırışta aralarında ağır gri taşlar yükselip duvar olur. Son boşluktan tavşanına sarılmış bebeğin korkmuş gözleri görünür.",
   mood="poetic, dramatic Pixar parenting metaphor — symbolic and family-safe.",
   env="Dim cool-blue evening child's bedroom with wooden parquet floor and a moonlit window. Anne stands on SCREEN LEFT leaning forward; Cocuk stands on SCREEN RIGHT hugging a soft grey plush bunny. Stylized harmless cartoon flames flicker above Anne's hair as a symbol of anger (they never touch anything, nothing burns).",
   cam="Medium-wide shot of both (0.00–4.80 s); then one smooth natural push-in toward the last small gap in the stone wall, ending on Cocuk's teary eyes and bunny seen through the gap.",
   sfx="a muffled wordless grumbling sound (no intelligible words), heavy stone blocks thudding into place 'THUD-THUD', then sudden silence",
   gaze="Anne frowns impatiently toward Cocuk; Cocuk looks up at Anne with sad puppy eyes, then peeks through the gap.",
   cextra="FAMILY-SAFE: a gentle poetic parenting metaphor. Anne is an ADULT mother about 30 years old. No physical contact, no hitting, no yelling at the child; her impatience is shown only by a grumpy face, pointing at the toys and the symbolic wall. Cocuk is safe, simply sad.",
   move="Anne stays on SCREEN LEFT, Cocuk stays on SCREEN RIGHT; neither walks. Only the stone blocks rise from the floor between them.",
   beats=[("0.00–2.40 s", "Anne stands with a frustrated grumpy cartoon face, pointing at the messy toys on the floor and grumbling (muffled, no words), small cartoon flames flickering above her hair; Cocuk hugs her bunny with a sad pout."),
          ("2.40–4.80 s", "With every grumpy gesture heavy rough grey stone blocks slide up from the floor between them and stack quickly into a wall, rising above Cocuk's head."),
          ("4.80–7.50 s", "The wall nearly closes; through the last small gap Cocuk's big sad eyes and her bunny peek out.")],
   end="7.50"),
  dict(t="Pişman anne taşları söker, yıllar geçer, saçları ağarır", loc="Taş duvarın önü (K1 devamı)", mode="ext", **{"from": "B5-K1"},
   chars=["anne"], ref="7–15 sn: anne şok, duvara sarılıp taşları çeker; yıllar geçer, saç gri, kırışıklık",
   tr="Alevler söner, anne ne yaptığını anlar. Panikle taşları tek tek söker; söktükçe yıllar geçer: saçları gümüş-griye döner, yüzünde kırışıklıklar belirir. Çatlaklardan sıcak altın ışık sızar.",
   env="The camera eases back from the gap to frame Anne on SCREEN LEFT facing the tall dark blue-grey stone wall on SCREEN RIGHT, in the dim blue room. The cartoon flames are gone.",
   cam="Smooth natural ease back from the gap to a medium side shot of Anne at the wall (0.00–1.20 s); then a gentle drift closer to her face as she ages. Normal speed.",
   sfx="stone scraping, heavy blocks dropping to the wooden floor, desperate trembling breaths",
   gaze="Anne stares at the wall and the opening she makes with desperate teary determination.",
   cextra="TIME-PASSING EFFECT: Anne ages smoothly IN PLACE while working — same face identity, same sweater; only hair turns silver-grey, gentle wrinkles appear, posture slightly older.",
   move="Anne stays in front of the wall, pulling blocks out with both hands; she does not walk away.",
   beats=[("0.00–1.60 s", "Anne's grumpy face melts into shocked regret; hands to her mouth."),
          ("1.60–4.20 s", "She grabs a stone block and pulls it out, then another, dropping them to the floor, frantic."),
          ("4.20–7.50 s", "As she keeps pulling, years pass in one seamless transformation: her hair turns silver-grey, wrinkles appear; warm golden light starts to glow through the cracks.")],
   end="7.50"),
  dict(t="Açılan duvardan büyümüş kızı ve torunlar (final)", loc="Duvarın açıklığı → altın ışıklı salon (K2 devamı)", mode="ext", **{"from": "B5-K2"},
   chars=["anne"], castx="Büyümüş kız + 2 torun (yazılı tarif)", ref="15–20 sn: büyümüş kız torunlara sarılı, yaşlı anne elini uzatır, kız durdurur; yaşlı annenin ağlayan yüzü",
   tr="Son taşlar düşer; açıklıktan altın ışıklı salonda büyümüş kızı iki küçük çocuğuna sarılmış görünür. Yaşlı anne titreyen elini uzatır; büyümüş kız soğuk bir bakışla elini kaldırıp onu durdurur. Final: yaşlı annenin gözünden tek damla yaş.",
   env="The last stones tumble, opening a wide jagged hole in the wall onto a warm golden-lit living room. Inside on the floor: the baby now grown up (about 28, same blue-green eyes and golden-light-brown wavy hair, soft yellow cardigan) hugging her two small children — a 4-year-old boy in a red sweater and a 2-year-old girl with a pink bow — and the old grey plush bunny. Old silver-haired Anne is in the shadowed foreground on SCREEN LEFT.",
   cam="Over-the-shoulder from behind old Anne toward the opening (0.00–5.00 s); then one smooth natural move around to a close-up of old Anne's face, then hold.",
   sfx="tumbling stones, soft distant children's laughter, then a quiet tearful breath",
   gaze="The grown daughter looks up at the opening, expression cooling; old Anne gazes at her with longing love, then lowers her eyes.",
   hextra="The grown daughter is an adult about 160 cm; her two children are small (boy ~100 cm, girl ~80 cm).",
   cextra="The grown daughter and the two kids are new characters described in text only; they stay inside the living room behind the opening.",
   move="Old Anne stays on SCREEN LEFT; only her arm reaches. The grown daughter stays seated with the kids; only her arm lifts.",
   beats=[("0.00–2.40 s", "The last bricks fall; golden light floods through. The grown-up daughter hugs her two little kids and the bunny, all smiling."),
          ("2.40–4.80 s", "Old Anne reaches one trembling hand toward them; the daughter looks up, her smile fades, and she raises her palm firmly toward Anne — a quiet 'stop'."),
          ("4.80–7.50 s", "Close-up of old silver-haired Anne: her lips tremble and a single shiny tear rolls down her wrinkled cheek.")],
   end="7.50"),
 ]))

# ---------------- B6 ----------------
EPS.append(dict(n=6, title="GÜLEN MASKE TAKAN BABA", src="7.mp4", meta="Orijinal 15 sn · 5 klip (4+4+4+4+6) · Derin duygusal · 5 mekân",
 capcut="Orijinal 15.2 sn. Flow'da kısa üret: K1–K4 4 sn, K5 6 sn = 22 sn. Kırpmadan arka arkaya diz; tempoyu orijinale yaklaştırmak istersen K2 ve K3'ü 2'şer sn'ye kısalt (≈18 sn). Geçiş yok (sert kesme), hüzünlü keman; K5'te müzik sadeleşsin.",
 cover_text="HERKESE GÜLEN BABA 🎭", cover_refs="baba.jpeg",
 cover=cover("HERKESE", "GÜLEN BABA", "warm yellow-to-orange gradient", "cold navy-to-blue gradient",
   "In a dark blue moonlit bedroom big burly Baba sits in bed holding a smiling mask of his own face in front of his chest; above the mask his real face is exhausted, red-eyed, tears on his beard.",
   "baba.jpeg = Baba"),
 caption="Dışarıda güçlü, evde neşeli… Ama gece ışıklar kapanınca o maske iniyor. 🎭💔\n\nİçini kimseye dökemeyen tüm babalara selam olsun. Babana bugün nasılsın diye sor 🤍\n\n#evinsesi #baba #babalar #duygusal #farkındalık #animasyon",
 clips=[
  dict(t="Banyo aynasında gülen maskeyi takma", loc="Sıcak ışıklı banyo aynası", mode="new", chars=["baba"],
   ref="0–3 sn: yorgun yüz, kendi gülen maskesini takar, aynada gülümser",
   tr="Aynada bitkin ve üzgün baba, elinde kendi gülümseyen yüzünün maskesini tutuyor. Maskeyi yüzüne yerleştirir, kenarlarını düzeltir; aynada anında neşeli görünür.",
   mood="quiet, poignant drama.",
   env="Warm-lit bathroom: large mirror, ceramic sink, glass shower behind. The camera looks at Baba's reflection in the mirror, his shoulder slightly visible in the foreground. He wears a grey t-shirt (same face, hair, beard) and holds a thin flexible prop mask of his OWN face with a big cheerful smile.",
   dur=4, cam="Steady medium close-up on the mirror reflection; one gentle natural push-in toward the reflection (1.60–3.00 s).",
   sfx="a heavy tired sigh, a soft click as the mask settles",
   gaze="Baba looks at his own eyes in the mirror with drooping sad brows, then at his masked smiling reflection.",
   move="Baba stands still in front of the mirror; only his arms and hands move.",
   beats=[("0.00–1.60 s", "Baba stares at his tired, sad reflection, heavy eyebrows drooping, holding the smiling mask at chest height."),
          ("1.60–3.00 s", "He lifts the mask and presses it onto his face, adjusting its edges with his fingers."),
          ("3.00–3.60 s", "His reflection now beams back with a bright cheerful smile.")],
   end="3.60"),
  dict(t="Ofiste güler yüzle yürüyüş", loc="Aydınlık modern ofis", mode="new", chars=["baba"],
   ref="3–5 sn: ofiste elinde klasörle gülümseyerek yürür",
   tr="Maskeli baba ofiste elinde klasörle neşeyle yürür, iş arkadaşlarına gülümseyip başını sallar.",
   env="Bright modern open office with white desks, laptops, glass walls and plants; a few blurred coworkers far in the background. WORK OUTFIT (same face, hair, beard): light-blue button-up shirt tucked into beige chinos with a brown belt. His face shows the bright cheerful smile of the mask.",
   dur=4, cam="Smooth tracking shot moving backward ahead of Baba at normal walking speed.",
   sfx="office ambience, footsteps, keyboard typing",
   gaze="Baba smiles brightly toward coworkers off to his side.",
   cextra="Background coworkers stay blurred and far away, no faces in focus.",
   move="Baba walks forward steadily along the aisle; no turning back, no sudden moves.",
   beats=[("0.00–2.00 s", "Baba walks briskly through the office holding a clipboard, wide cheerful smile."),
          ("2.00–3.60 s", "He nods and smiles at someone off-screen, keeps walking confidently.")],
   end="3.60"),
  dict(t="Kafede arkadaşlarla kahkaha", loc="Açık hava kafe masası, güneşli şehir", mode="new", chars=["baba"], castx="3 arkadaş (yazılı tarif)",
   ref="5–7 sn: arkadaşlarla masada kahkaha, su bardağı kaldırır",
   tr="Baba açık hava kafede üç arkadaşıyla masada; herkes gülüyor, baba bardağını kaldırıp kahkaha atar.",
   env="Sunny outdoor café terrace with a round table, glasses of water, red-brick buildings and trees behind. Baba sits in the center in his light-blue shirt (same face, hair, beard, bright smile). Three male friends sit around him: one in a brown sweater with glasses, one in a grey shirt with a mustache, one in a dark jacket.",
   dur=4, cam="TOTAL CAST = FOUR: completely static medium-wide tripod shot, NO pan, NO zoom.",
   sfx="café ambience, glasses clinking, warm group laughter (no words)",
   gaze="Everyone looks at each other laughing; Baba laughs toward the friend on his left.",
   hextra="The three friends are normal adult men (~175 cm), all clearly smaller and slimmer than big burly Baba.",
   cextra="The three friends are new characters in the same 3D Pixar style, described in text; they never look like Baba.",
   move="All four stay seated in their chairs; only heads, faces and hands move.",
   beats=[("0.00–1.60 s", "The friends laugh at a joke; Baba throws his head back laughing with a big smile."),
          ("1.60–3.60 s", "Baba raises his water glass cheerfully toward them; they clink glasses, all laughing.")],
   end="3.60"),
  dict(t="Evde kızıyla blok kulesi ve sarılma", loc="Güneşli salon halısı", mode="new", chars=["baba", "cocuk"],
   ref="7–10 sn: halıda ahşap blok kulesi, kız blok koyar, babasının boynuna sarılır",
   tr="Baba halıda bağdaş kurmuş, maskeli gülümsemesiyle kızıyla ahşap blok kulesi yapıyor. Kız bloğu koyar, sevinçle babasının boynuna sarılır; baba gülümser ama gözleri yorgun kapanır.",
   env="Sunny cozy living room: beige sofa, bookshelf, framed pictures, soft rug. A tall wooden block tower on the rug with loose blocks around. Baba (light-blue shirt, beige chinos, same face and beard) sits cross-legged on SCREEN RIGHT; Cocuk kneels at the tower on SCREEN LEFT.",
   dur=4, cam="Static medium shot, tripod; a subtle natural push-in during the hug only.",
   sfx="wooden block taps, happy baby giggles",
   gaze="Cocuk beams at the tower, then hugs Baba with closed happy eyes; Baba smiles at her, then closes his tired eyes.",
   move="Baba stays seated cross-legged; Cocuk stays on her knees and only leans forward into his arms.",
   beats=[("0.00–1.20 s", "Cocuk places a wooden block on top of the tower and claps, giggling; Baba smiles brightly."),
          ("1.20–2.60 s", "Cocuk leans in and hugs Baba; he puts one big arm around her."),
          ("2.60–3.60 s", "Baba keeps smiling for her, but his eyes look quietly tired.")],
   end="3.60"),
  dict(t="Gece yatakta maskeyi indirme — ağlayan gerçek yüz", loc="Karanlık mavi ışıklı yatak odası", mode="new", chars=["baba"],
   ref="10–15 sn: yatakta maskeli oturur, maskeyi indirir, altında ağlayan gerçek yüz",
   tr="Gece karanlıkta yatakta tek başına oturan baba hâlâ maskeli. Ellerini kaldırıp maskeyi indirir; altından gözleri kızarmış, yaşlar süzülen yorgun gerçek yüzü çıkar. Maskeyi göğsünün önünde tutup ona bakar.",
   mood="raw, silent midnight vulnerability.",
   env="Dark bedroom in deep blue moonlight. Baba sits upright alone in bed under a navy blanket, in a grey t-shirt, the smiling mask still on his face. Frontal composition, Baba centered.",
   dur=6, cam="Frontal medium shot; one smooth natural push-in to a medium close-up as the mask comes down.",
   sfx="deep night silence, a heavy shaky exhale, one quiet sniff",
   gaze="Baba's red-rimmed teary eyes look down at the smiling mask in his hands.",
   move="Baba stays seated in bed; only his arms and hands move.",
   beats=[("0.00–1.60 s", "Baba sits still with the bright smiling mask on; he raises both hands to its edges."),
          ("1.60–3.60 s", "He pulls the mask down off his face to his chest, revealing his real exhausted face: sad brows, red-rimmed eyes."),
          ("3.60–5.60 s", "Tears roll down his bearded cheeks as he stares at the smiling mask in his hands.")],
   end="5.60"),
 ]))

# ---------------- B7 ----------------
EPS.append(dict(n=7, title="YORGAN ALTI HORTUM", src="8.mp4", meta="Orijinal 12.6 sn · 2 klip (8+8) · Komedi",
 capcut="16 sn çıkar; K2 sonunu ~3 sn kırp → ~13 sn. Sinsi komik caz; son saniyelere 'prrt / puff' komik efekt ekle.",
 cover_text="GECE ÇÖZÜMÜ BULUNDU 😂", cover_refs="baba.jpeg, anne.jpeg",
 cover=cover("GECE ÇÖZÜMÜ", "BULUNDU", "lime-green-to-yellow gradient", "bright orange gradient",
   "Cozy night bedroom: big burly Baba sleeps blissfully under a grey blanket; petite Anne in pink pajamas with a mischievous smirk tucks a long shiny silver flexible air duct under the blanket near his back, the other end leading to the open window.",
   "baba.jpeg = Baba, anne.jpeg = Anne"),
 caption="Kuru fasulye gecesinden sonra odada hayatta kalma rehberi… 😂💨\n\nBu taktiği kime uygulaman gerek? Etiketle 👇\n\n#evinsesi #çiftkomedi #evlilik #komedi #animasyon",
 clips=[
  dict(t="Baba yatağa girer uyur, anne yorgan altına hortum sokar", loc="Gece loş lambalı yatak odası, pencerede şehir", mode="new",
   chars=["baba", "anne"], ref="0–4 sn: baba dört ayak yatağa çıkar, yatar; anne gümüş hortumu yorgan altına sokar",
   tr="Baba yatağa emekleyip uzanır, yorganı çeker, anında uyur. Pembe pijamalı anne sinsi gülümsemeyle kalın gümüş esnek havalandırma hortumunun ucunu yorganın altına, babanın belinin yanına sokar.",
   mood="cheeky slapstick couple comedy.",
   env="Cozy night bedroom with warm bedside lamps, beige curtains, a big bed with grey blanket, and a large window showing a starry night city on SCREEN RIGHT. NIGHT OUTFITS (same faces/hair): Baba wears a grey t-shirt and red plaid pajama pants; Anne wears a pink satin button pajama set. Anne holds a long thick shiny silver flexible aluminum air duct.",
   cam="Static medium-wide shot, tripod, whole bed visible.",
   sfx="a cozy yawn, mattress creak, a peaceful snore, crinkly aluminum duct sounds",
   gaze="Baba closes his eyes in blissful sleep; Anne glances slyly at him with a mischievous smirk.",
   move="Baba climbs onto the bed and lies down in place. Anne stays at the bed's side on SCREEN RIGHT, only bending and using her arms.",
   beats=[("0.00–2.60 s", "Baba crawls onto the bed on all fours, flops onto his side and pulls the grey blanket over himself."),
          ("2.60–4.20 s", "He is instantly asleep with a blissful smile and a soft snore."),
          ("4.20–7.50 s", "Anne lifts the blanket edge near his lower back and tucks one end of the silver duct under it, grinning mischievously; Baba keeps sleeping.")],
   end="7.50"),
  dict(t="Hortumu pencereden dışarı çıkarma", loc="Aynı odanın penceresi → gece sokağı (K1 devamı)", mode="ext", **{"from": "B7-K1"},
   chars=["anne"], ref="4–12.6 sn: hortumu pencereye götürür, dışarı uzatır, gülümser; dışarıdan sarkan hortum",
   tr="Anne hortumun diğer ucunu pencereye taşır, pencereyi açıp hortumu dışarı uzatır, zaferle gülümser. Kamera pencereden dışarı bakar: palmiyeli gece sokağının üstünde gümüş hortum sarkıyor, hafifçe titreyip küçük bir hava püfü çıkarır.",
   env="Same bedroom; Anne walks the silver duct to the large window on SCREEN RIGHT. Outside: a quiet night street with palm trees, lamp posts and houses with lit windows.",
   cam="Smooth lateral glide right following Anne to the window at normal speed (0.00–2.00 s); hold on her at the window; then a smooth move to look out of the window at the duct hanging outside over the street (5.00–7.50 s).",
   sfx="crinkly duct sounds, a window sliding open, a tiny comic air puff",
   gaze="Anne looks at the window while working, then grins proudly out at the street.",
   move="Anne walks three steps to the window and stays there.",
   beats=[("0.00–2.40 s", "Anne carries the long silver duct across to the window."),
          ("2.40–5.00 s", "She slides the window open and pushes the duct end outside, then leans on the sill with a proud cheeky grin."),
          ("5.00–7.50 s", "View out of the window: the silver duct end hangs out over the quiet palm-lined night street; it wobbles and lets out one tiny comic puff of air.")],
   end="7.50"),
 ]))

# ---------------- B8 ----------------
EPS.append(dict(n=8, title="DIŞARIDA DEV KORUYUCU, EVDE MİNİCİK", src="9.mp4", meta="Orijinal 27.5 sn · 5 klip (5×8) · Komedi + duygusal",
 capcut="40 sn çıkar; ~28 sn için: K1 7 sn, K2 6 sn, K3 5 sn, K4 tam, K5 tam (son 2 sn kısalabilir). Yağmur sesi + sıcak duygusal piyano.",
 note="K3'te baba bilerek ~70 cm'lik minik haline küçülür (orijinaldeki gibi). K4–K5'te bu küçük ölçü sabit kalır; bu iki klipte baba.jpeg yine yüklenir (yüz kimliği için).",
 cover_text="DIŞARIDA DEV EVDE BEBEK 🐻", cover_refs="baba.jpeg, anne.jpeg",
 cover=cover("DIŞARIDA DEV", "EVDE BEBEK", "bold navy-to-blue gradient", "soft pink-to-rose gradient",
   "Left half: on a rainy street giant burly Baba in a navy coat catches a soccer ball one-handed above petite Anne protectively. Right half: on a cozy sofa, a tiny 70 cm version of the same Baba wrapped in a blanket sips from a huge white mug while Anne hugs him and kisses his head.",
   "baba.jpeg = Baba, anne.jpeg = Anne"),
 caption="Dışarıda herkesin çekindiği o dev adam… Evin kapısından girdiği an. 🐻🥹\n\nEşinin yanında kalkanlarını indiren tüm güzel kalpli adamlara gelsin 🤍\n\n#evinsesi #çift #evlilik #sevgi #komedi #duygusal",
 clips=[
  dict(t="Yağmurlu sokakta köpeğe karşı koruma ve araba su sıçratması", loc="Yağmurlu gri şehir kaldırımı", mode="new",
   chars=["baba", "anne"], ref="0–5 sn: rottweiler havlar, baba anneyi kolunun arkasına alır; araba geçerken kaldırımda yer değiştirir",
   tr="Yağmurlu kaldırımda bir rottweiler havlayarak yaklaşır; baba kolunu açıp anneyi arkasına alır, köpek geri çekilir. Bir araba su birikintisine yaklaşınca baba yol tarafına geçer; sıçrayan su babanın paltosuna gelir, anne kuru kalır.",
   mood="heroic, warm and slightly funny protectiveness.",
   env="Rainy grey city sidewalk with wet reflective pavement, autumn trees and tall buildings in fog. OUTDOOR OUTFITS (same faces/hair): Baba wears a long dark-navy wool coat over a cream cable-knit sweater and dark jeans; Anne wears a long beige coat over her mustard sweater, cream pants and white winter boots. Baba walks on SCREEN LEFT, Anne on SCREEN RIGHT.",
   cam="Front tracking shot moving backward ahead of the couple at normal walking speed.",
   sfx="steady rain, a dog barking twice, a car passing with a water splash",
   gaze="Baba glares protectively at the dog, then checks the car; Anne looks up at him with admiring eyes.",
   cextra="FAMILY-SAFE: the dog only barks from a distance and backs off; no biting, no contact.",
   move="Both walk forward steadily together; Baba only extends his arm and steps around Anne once to switch to the street side.",
   beats=[("0.00–2.80 s", "A barking rottweiler rushes in from the left; Baba steps forward and spreads his huge arm in front of Anne with a fierce glare; the dog stops and backs away."),
          ("2.80–5.60 s", "A car approaches along the puddled curb; Baba smoothly steps around so he walks on the street side and Anne on the inside."),
          ("5.60–7.50 s", "The car splashes water onto Baba's coat while Anne stays dry; he shrugs it off and keeps walking.")],
   end="7.50"),
  dict(t="Uçan topu tek elle yakalama ve şemsiye", loc="Aynı yağmurlu kaldırım, park çiti önü (K1 devamı)", mode="ext", **{"from": "B8-K1"},
   chars=["baba", "anne"], ref="5–13 sn: park çitinden top uçar, baba tek elle yakalar; şemsiyeyi anneye tutar",
   tr="Park çitinin üstünden bir futbol topu annenin kafasına doğru uçar; baba tek eliyle havada yakalar, anne eğilip sonra hayranlıkla bakar. Yağmur artar, baba büyük siyah şemsiyeyi açıp anneye tutar.",
   env="The couple continues along the sidewalk past a chain-link park fence with green grass behind it.",
   cam="Front-side medium shot tracking at normal walking speed.",
   sfx="rain, a soccer ball smack into a palm, an umbrella popping open, heavier rain on fabric",
   gaze="Baba watches the ball, then looks down softly at Anne; Anne flinches, then looks up at him amazed.",
   move="Both keep walking side by side; Baba only lifts one arm to catch and then opens the umbrella.",
   beats=[("0.00–3.00 s", "A soccer ball flies over the fence toward Anne's head; Baba raises one huge hand and catches it mid-air; Anne ducks, then looks up in admiration."),
          ("3.00–5.00 s", "Baba tosses the ball back over the fence with a casual nod."),
          ("5.00–7.50 s", "The rain gets heavier; Baba opens a big black umbrella and holds it fully over Anne, his own shoulder getting wet.")],
   end="7.50"),
  dict(t="Eve girip paltoyu çıkarınca minicik olma", loc="Sıcak ev antresi, kapı içi", mode="new",
   chars=["baba", "anne"], ref="13–17 sn: kapıdan girer, paltoyu çıkarır, ~70 cm'ye küçülür; anne paltoyu tutar",
   tr="Ev kapısı kapanır, baba derin nefes verir. Anne paltosunu çıkarmasına yardım eder; palto omuzlarından kayarken baba sihirli ve sevimli şekilde ~70 cm'lik minik haline küçülür. Anne paltoyu tutup ona şefkatle bakar.",
   env="Warm cozy home entryway just inside a dark wooden front door, a coat rack, green-painted hallway, warm wood floor. Baba wears the dark-navy wool coat over a cream cable-knit sweater and dark jeans; Anne already took off her coat and wears her mustard sweater and cream pants. Baba stands CENTER, Anne on SCREEN RIGHT behind him.",
   cam="Medium-wide shot; gentle natural tilt down as Baba shrinks, then hold.",
   sfx="front door clicking shut, a deep tired exhale, a cute cartoon shrinking whistle, tiny footsteps",
   gaze="Tiny Baba looks up at Anne with shy tired eyes; Anne looks down at him with a melting smile.",
   hextra="SPECIAL: starting at 190 cm, between 2.40 and 6.00 s Baba magically and smoothly shrinks to about 70 cm (reaching Anne's hip) — same face, beard, cream sweater and dark jeans, scaled down. After that he stays 70 cm.",
   move="Baba stays on the same spot while shrinking; Anne stays behind him, only her arms move to take the coat.",
   beats=[("0.00–2.40 s", "The door shuts. Baba exhales deeply, shoulders drooping, and starts sliding off his heavy navy coat; Anne helps from behind."),
          ("2.40–6.00 s", "As the coat comes off, Baba shrinks smoothly into a tiny 70 cm version of himself in his cream sweater, looking small and tired."),
          ("6.00–7.50 s", "Anne holds the big coat and smiles down at him lovingly; tiny Baba takes two small steps forward into the hall.")],
   end="7.50"),
  dict(t="Kanepede battaniye, el tutma ve sıcak kupa", loc="Yağmurlu akşam salon kanepesi", mode="new",
   chars=["baba", "anne"], ref="17–21 sn: minik baba kanepede, anne battaniye sarar, elini tutar, kupa verir",
   tr="Minik baba kanepenin kenarında oturuyor, ayakları yere değmiyor. Anne yanına oturup omzuna battaniye sarar, minik ellerini tutar, sonra sıcak kakao kupasını verir; baba iki eliyle tutup yudumlar.",
   env="Cozy living room in rainy evening: grey-brown sofa, window with rain behind, warm lamp light. Anne (mustard sweater, cream pants) sits on SCREEN RIGHT; tiny 70 cm Baba (cream cable-knit sweater, dark jeans, boots) sits beside her on SCREEN LEFT, his feet dangling above the floor. A cream knit blanket and a white mug.",
   cam="Medium shot; one smooth natural push-in to a medium close-up for the mug moment.",
   sfx="rain on the window, soft blanket rustle, a small warm sip",
   gaze="Baba looks down shyly, then at the mug; Anne looks at him tenderly.",
   hextra="SPECIAL SCALE: Baba stays the tiny 70 cm version for this entire clip (same face, beard and clothes, tiny hands); Anne is normal 152 cm.",
   move="Both stay seated on the sofa; only arms and heads move.",
   beats=[("0.00–2.60 s", "Anne wraps the cream knit blanket around tiny Baba's shoulders."),
          ("2.60–4.60 s", "She holds his small hands in hers and rubs them warm; he looks up with sad puppy eyes."),
          ("4.60–7.50 s", "Anne hands him a white mug of hot cocoa (huge in his tiny hands); he holds it with both hands and takes a careful sip.")],
   end="7.50"),
  dict(t="Sarılma, başına öpücük ve huzur (final)", loc="Aynı kanepe (K4 devamı)", mode="ext", **{"from": "B8-K4"},
   chars=["baba", "anne"], ref="21–27.5 sn: anne onu kucaklar, başını öper, ikisi gözleri kapalı gülümser",
   tr="Anne kupayı alıp kenara koyar ve minik babayı battaniyesiyle birlikte göğsüne çeker. Baba şaşırıp gözlerini açar, sonra erir. Anne başını öper, yanağını başına yaslar; ikisi de gözlerini kapatıp gülümser.",
   env="Same sofa, same light.",
   cam="Smooth natural push-in to a close-up of both faces, then hold.",
   sfx="rain, soft fabric rustle, a tiny kiss, a contented sigh",
   gaze="Tiny Baba looks up surprised, then closes his eyes; Anne closes her eyes, cheek on his head.",
   hextra="SPECIAL SCALE: Baba stays the tiny 70 cm version.",
   move="Both stay seated; Anne pulls him into her arms without standing.",
   beats=[("0.00–2.40 s", "Anne sets the mug aside and pulls tiny Baba into a big hug against her chest; his eyes go wide in surprise."),
          ("2.40–4.80 s", "She kisses the top of his head; he looks up at her with shiny melting eyes."),
          ("4.80–7.50 s", "She rests her cheek on his head, both close their eyes, Baba with the happiest safest smile.")],
   end="7.50"),
 ]))

# ---------------- B9 ----------------
EPS.append(dict(n=9, title="KAPIDA BABASINI BEKLEYEN MİNİK KIZ", src="10.mp4", meta="Orijinal 15 sn · 3 klip (8+8+8) · Duygusal · tüm aile",
 capcut="24 sn çıkar; ~17 sn için K1 6 sn, K2 5 sn, K3 tam. Yumuşak hüzünlü piyano; K3'te yaylılar yükselsin.",
 cover_text="BABAMI BEKLERKEN UYUDUM 🥹", cover_refs="baba.jpeg, anne.jpeg, cocuk.jpeg",
 cover=cover("BABAMI", "BEKLERKEN UYUDUM", "warm yellow-to-orange gradient", "soft lilac-to-purple gradient",
   "Night entryway in blue moonlight: the tiny baby sleeps on a small blue cushion under a lilac blanket right against the closed wooden front door; the door opens with warm light, big burly Baba kneels with glistening eyes reaching for her, Anne smiling softly behind with a finger on her lips.",
   "baba.jpeg = Baba, anne.jpeg = Anne, cocuk.jpeg = baby girl"),
 caption="“Baba işe gitti” desen de anlamaz… Akşama kadar o kapının önünde bekler. 🥹🚪\n\nEve dönünce bütün yorgunluğu alan o kucak 🤍 Bu videoyu bir babaya gönder 👇\n\n#evinsesi #babakız #kızbabası #aile #duygusal #animasyon",
 clips=[
  dict(t="Babanın işe gidişi, kapı kapanır, kızın yüzü düşer", loc="Gün ışıklı ev girişi, açık ahşap kapı", mode="new",
   chars=["baba", "anne", "cocuk"], ref="0–4.5 sn: baba kızı öper, yere bırakır, el sallar, çıkar; yakın planda gülen yüz ağlamaklı olur",
   tr="Baba kızını öper, yere bırakır, el sallayıp kapıdan çıkar, kapı kapanır. Kamera kızın yüzüne iner: önce gülümser, sonra dudağı titrer, gözleri dolar, minik ellerini kapıya uzatır. (Anne koridorun dibinde, flu.)",
   mood="bittersweet family love.",
   env="Sunlit home entryway with a dark wooden front door open to a bright green garden, a woven doormat, sage-green walls. Baba stands in the doorway holding Cocuk; Anne stands far back in the hallway on SCREEN LEFT, softly blurred.",
   cam="Medium shot of the doorway; after the door closes (4.20 s) a smooth natural move down and in to a close-up of Cocuk's face, then hold.",
   sfx="baby giggle, footsteps, the door clicking shut, then a tiny sad whimper",
   gaze="Baba smiles at Cocuk waving; Cocuk watches the door close, then her face falls.",
   move="Baba sets Cocuk down on the doormat, steps out through the door and closes it. Cocuk stays on the doormat. Anne stays in the far background.",
   beats=[("0.00–2.00 s", "Baba hugs Cocuk and she giggles, hugging his neck."),
          ("2.00–4.20 s", "He sets her down on the doormat, waves goodbye with a warm smile, steps outside and closes the door."),
          ("4.20–7.50 s", "Close-up: Cocuk smiles at the door for a second, then her lower lip trembles, her big eyes fill with tears and she reaches both tiny hands toward the door.")],
   end="7.50"),
  dict(t="Kapıya yaslanıp bekleme: tavşan, pasta, baloncuk", loc="Aynı giriş, kapının dibi (K1 devamı)", mode="ext", **{"from": "B9-K1"},
   chars=["anne", "cocuk"], ref="4.5–10 sn: kapıya yaslanır; anne tavşan, sonra mumlu pasta ve baloncuk getirir; kız ilgilenmez, yastığa uzanır",
   tr="Kız kapıya yürüyüp sırtını kapıya yaslayıp oturur. Anne diz çöküp gri peluş tavşan uzatır, sonra mumlu minik pasta getirir, etrafta sabun baloncukları; kız bakmaz bile. Işık akşama döner, kız küçük mavi yastığa uzanır.",
   env="Same entryway; the door is closed. Cocuk sits on the floor leaning her back against the door on SCREEN RIGHT; Anne kneels beside her on SCREEN LEFT.",
   cam="Smooth ease back from the close-up to a medium shot of the door bottom (0.00–1.50 s), then steady.",
   sfx="tiny sniffles, soft popping soap bubbles, a quiet sigh",
   gaze="Anne looks at Cocuk with gentle hope; Cocuk keeps her sad eyes on the floor and the door.",
   move="Cocuk toddles one step to the door and sits; Anne walks in from SCREEN LEFT, kneels and stays beside her. Only arms move after that.",
   beats=[("0.00–2.00 s", "Cocuk toddles to the door and sits down with her back against it, pouting."),
          ("2.00–4.20 s", "Anne kneels and offers a grey plush bunny; Cocuk turns her face away."),
          ("4.20–6.20 s", "Anne offers a tiny cake with one lit candle while soap bubbles float around; Cocuk barely glances."),
          ("6.20–7.50 s", "The light warms to evening; Cocuk lies down on a small blue cushion by the door.")],
   end="7.50"),
  dict(t="Gece: kapı açılır, baba kızı kucağına alır", loc="Gece ay ışıklı aynı giriş", mode="new",
   chars=["baba", "anne", "cocuk"], ref="10–15 sn: kız kapı dibinde uyuyor, baba girer, diz çöker, kız uyanır, omzunda huzurla gülümser",
   tr="Gece kız kapının dibinde mavi yastıkta, lila battaniye altında uyuyor. Kapı açılır, baba girer; anne parmağını dudağına koyar. Baba diz çöküp saçını okşar, kız yaşlı gözlerini açıp babasını tanır; baba onu kucağına alır, kız omzunda gözleri kapalı gülümser.",
   mood="tear-jerking, heartwarming reunion.",
   env="Same entryway at night in cool blue moonlight, a warm lamp glow from the hallway. Cocuk sleeps on the floor right next to the closed wooden door on a small blue cushion under a lilac blanket. Anne stands in the hallway on SCREEN LEFT.",
   cam="Medium-wide shot of the door (0.00–2.40 s); smooth natural push-in as Baba kneels; ends in a medium close-up of Cocuk on Baba's shoulder.",
   sfx="a quiet door creak, soft footsteps, a tiny sleepy baby sigh",
   gaze="Anne looks at Baba with a gentle 'shh'; Baba looks down at his daughter with glistening eyes; Cocuk opens teary eyes, recognizes him, then closes them smiling.",
   move="Baba enters through the door, takes one step and kneels beside Cocuk; Anne stays in the hallway. Cocuk is lifted directly onto Baba's shoulder.",
   beats=[("0.00–2.40 s", "The door eases open; Baba steps in tired. Anne raises one finger to her lips and points down at the sleeping baby."),
          ("2.40–4.40 s", "Baba's eyes glisten; he kneels and gently strokes her hair."),
          ("4.40–5.80 s", "Cocuk opens her big teary eyes, sees him, and her face lights up."),
          ("5.80–7.50 s", "Baba lifts her onto his broad shoulder; she snuggles in with a blissful closed-eye smile, Baba closing his eyes warmly.")],
   end="7.50"),
 ]))

# ---------------- B10 ----------------
EPS.append(dict(n=10, title="KENDİ KENDİNE UYUYAN MİNİK", src="11.mp4", meta="Orijinal 10 sn · 1 klip (8) · Sevimli",
 capcut="Tek klip 8 sn. Arkaya çok kısık (%10) müzik kutusu ninnisi.",
 cover_text="KENDİ KENDİNE UYUDU 😴", cover_refs="cocuk.jpeg",
 cover=cover("KENDİ KENDİNE", "UYUDU", "soft pink-to-rose gradient", "night blue-to-purple gradient",
   "Enchanting storybook bedroom with dark navy floral-tree wallpaper and a glowing flower ceiling lamp: the little toddler girl in a cozy long-sleeve pink bunny-print sleep outfit lies on top of a huge cream quilt, hugging a plush lamb, giving a big cute yawn with heavy sleepy eyes.",
   "cocuk.jpeg = baby girl"),
 caption="“Anne yorulma, ben kendimi uyuturum” modu açıldı… 😴✨\n\nŞu esnemeye erimeyen var mı? 🥹🤍\n\n#evinsesi #bebek #uyku #tatlı #animasyon",
 clips=[
  dict(t="Kocaman yatakta esneme ve uykuya dalma", loc="Masalsı yatak odası, büyük krem yorganlı ahşap yatak", mode="new",
   chars=["cocuk"], ref="0–10 sn: geniş planda kocaman yatakta minik bebek → yakın plan, kocaman esneme, uyku",
   tr="Kocaman yatağın ortasında pembe pijamalı minik bebek yan yatmış. Kamera geniş plandan yüzüne doğru kayar; bebek gözlerini ovuşturur, kocaman esner, gözleri kapanır ve mışıl mışıl uyur.",
   mood="irresistibly cute, cozy bedtime.",
   env="Enchanting warm storybook bedroom: dark navy wallpaper with trees, pears, birds and a crescent moon; wooden ceiling beams; a glowing pink lotus-flower pendant lamp; a carved wooden bed with a huge cream quilt with floral border; a bedside lamp and a white ceramic bunny; a fluffy white lamb plush on the patterned rug. Cocuk lies on her side in the middle of the bed in a pink pajama set with small white bunny prints (same face, curls, yellow hair clips).",
   cam="Start in a high medium-wide view showing how tiny she is in the huge bed; one smooth continuous push-in at normal speed (0.00–3.50 s) to a close-up of her face on the quilt, then hold.",
   sfx="soft quilt rustle, sleepy baby cooing, a big cute baby yawn, a tiny peaceful sigh",
   gaze="Cocuk's sleepy blue-green eyes blink at the pillow, then close.",
   move="Cocuk stays lying in the center of the bed; only her arm, face and eyelids move.",
   beats=[("0.00–3.50 s", "Cocuk lies on her side, rubbing one eye with her tiny fist, cooing sleepily as the camera glides closer."),
          ("3.50–5.40 s", "She gives a huge adorable yawn, mouth wide, eyes squeezing."),
          ("5.40–7.50 s", "Her eyelids flutter shut; she snuggles her cheek into the quilt and sleeps with a tiny peaceful smile.")],
   end="7.50"),
 ]))

USE={1: [8, 8], 2: [8, 8], 3: [8, 6, 4, 6, 8], 4: [8, 8, 8, 8], 5: [8, 7, 8], 6: [4, 4, 4, 4, 6], 7: [8, 5], 8: [7, 6, 5, 8, 6], 9: [6, 5, 8], 10: [8]}
for _e in EPS:
    for _c,_u in zip(_e['clips'],USE[_e['n']]): _c['use']=_u

# ===== OVERRIDES (filter fixes + short durations, 2026-12-14) =====
import re as _re
def _ep(n): return next(e for e in EPS if e["n"] == n)
def _shorten(c, dur):
    """Compress an 8 s clip's timings to dur seconds (actions end at dur-0.4)."""
    k = (dur - 0.4) / 7.5
    f = lambda m: f"{float(m.group(1))*k:.2f}"
    num = lambda t: _re.sub(r"(\d+\.\d{2})", f, t)
    for key in ("cam", "move", "hextra", "gaze"):
        if c.get(key): c[key] = num(c[key])
    c["beats"] = [(num(t), num(d)) for t, d in c["beats"]]
    c["end"] = f"{dur-0.4:.2f}"; c["dur"] = dur

# durations measured from source scene cuts
for n, durs in {3: [6, 6, 4, 4, 6], 8: [6, None, 6, None, None], 9: [6, None, 6]}.items():
    for c, d in zip(_ep(n)["clips"], durs):
        if d: _shorten(c, d)
for n, use in {3: [6, 6, 4, 4, 6], 4: [8, 8, 8, 8], 5: [8, 7, 8], 7: [8, 6], 8: [6, 6, 6, 8, 6], 9: [6, 5, 6]}.items():
    for c, u in zip(_ep(n)["clips"], use): c["use"] = u
_ep(3)["capcut"] = "Orijinal 22.6 sn. Flow'da kısa üret: K1 6, K2 6, K3 4, K4 4, K5 6 sn = 26 sn; kırpmadan diz. Geçişlerde yumuşak çapraz geçiş (0.3 sn). Sıcak duygusal piyano."
_ep(3)["meta"] = "Orijinal 22.6 sn · 5 klip (6+6+4+4+6) · Duygusal · çok mekân"
_ep(8)["capcut"] = "Orijinal 27.5 sn. K1 6 sn, K3 6 sn kısa üret; Uzat klipleri (K2, K5) 8 sn çıkar, 6 sn'ye kırp; K4 8 sn tam. Toplam ≈32 sn. Yağmur sesi + sıcak duygusal piyano."
_ep(8)["meta"] = "Orijinal 27.5 sn · 5 klip (6+U8+6+8+U8) · Komedi + duygusal"
_ep(9)["capcut"] = "Orijinal 15 sn. K1 6 sn, K3 6 sn kısa üret; K2 (Uzat) 8 sn çıkar, ilk 5 sn'yi kullan. Toplam ≈17 sn. Yumuşak hüzünlü piyano; K3'te yaylılar yükselsin."
_ep(9)["meta"] = "Orijinal 15 sn · 3 klip (6+U8+6) · Duygusal · tüm aile"
_ep(7)["capcut"] = "Orijinal 12.6 sn. K1 8 sn tam, K2 (Uzat) 8 sn çıkar, ilk 6 sn'yi kullan → ~14 sn. Sinsi komik caz; sona 'prrt / puff' komik efekt."

# B4: chat-approved filter-safe prompts
_b4 = _ep(4)["clips"]
_b4[1]["raw"] = '''Environment: A quiet, thoughtful Pixar-style moment in a marriage. A bright living room in warm golden late-afternoon light: a wooden dining table with a wicker laundry basket and a few folded towels on it, a sofa and a bookshelf in the background, a window with sheer curtains. Anne, a grown woman in her thirties and the lady of the house, stands at the table doing the laundry. The big soft plush red heart-shaped cushion covered with small grey cartoon nails sits on the table next to the basket. 3D Pixar/Disney animated feature style, warm cinematic lighting, vertical 9:16. No text, no subtitles, no watermark.

Camera movement: One continuous take, no cuts. Steady medium shot of Anne at the table; a gentle push-in to a medium shot of her face and the heart between 4.50 and 6.50 s, then hold. Natural real-time speed, no slow motion, no jumps.

Dialogue pacing: No spoken words, no music. Only sound effects: soft fabric rustle, a towel being folded, one quiet sigh. Final 0.5 seconds quiet.

Height rule: Anne (anne.jpeg) is a grown woman, 152 cm, normal adult proportions. She stays the same size the whole clip.

Characters: Upload anne.jpeg as a visual character reference. Anne: long wavy chestnut-brown hair with a cream bow, gold hoop earrings, mustard cable-knit sweater, cream pants. Keep her exact face and outfit. Only Anne is in the room. The grey cartoon nails are a symbolic metaphor for unkind words and stay only in the plush red heart cushion. Anne stands at the table the whole clip and does not walk away.

Gaze: Anne looks at the towels she folds, then at the heart cushion with a quiet, thoughtful, sad expression. She never looks into the camera.

Timing and dialogue: One continuous take, no words:
- 0.00–2.80 s: Anne takes a towel from the basket and folds it neatly, her face quiet and sad.
- 2.80–4.50 s: She places the folded towel on the pile and smooths it with her hand.
- 4.50–7.50 s: She stops, looks at the nail-covered heart on the table, gently touches it with her fingertips and lets out a small sigh, eyes glistening.
- 7.50–8.00 s: Hold still and quiet. End at 8.00 seconds.'''
_b4[1].update(t="Salonda çamaşır katlarken çivili kalbe bakma", loc="Gün batımı ışıklı salon, masa ve çamaşır sepeti",
              tr="Anne salonda masada çamaşır katlar; çivili kalp yastık masada duruyor. Durur, kalbe dokunur, iç çeker. (Filtre nedeniyle yatak odası/yatak çıkarıldı.)")
_b4[3]["raw"] = '''Environment: EXTEND — continue seamlessly from the exact last frame of B4-K3: same kitchen sink, same evening light, same camera position, same people and props. A married couple in their thirties, Baba and Anne. All nails are now out of the plush red heart cushion in Baba's hands; small dark holes remain in it. 3D Pixar/Disney animated feature style, warm cinematic lighting, vertical 9:16. No text, no subtitles, no watermark.

Camera movement: One continuous take, no cuts. Same framing; in the last 2.5 seconds a smooth gentle push-in to a close-up of the heart held between their hands. Natural real-time speed, no slow motion, no jumps.

Dialogue pacing: No spoken words, no music. Only sound effects: a soft sticky tape sound, a quiet sorry exhale, soft kitchen ambience. Final 0.5 seconds quiet.

Height rule: Baba is a tall, big, broad-shouldered grown man; Anne is a grown woman, his wife, a little shorter than him. Both stay the same size the whole clip.

Characters: Baba and Anne continue exactly as in the previous frame with the same faces and outfits (Baba: olive-green henley, light-brown beard; Anne: mustard cable-knit sweater, cream bow). They stand facing each other beside the sink, about one step apart. Only their arms and hands move. Nobody walks away.

Gaze: Baba looks at Anne with a sorry face; Anne looks at the heart, then up at Baba with a small sad smile. Nobody looks into the camera.

Timing and dialogue: One continuous take, no words:
- 0.00–2.60 s: Baba gently presses two small beige adhesive bandages over holes in the red heart cushion.
- 2.60–4.80 s: He turns to Anne and holds the heart out to her with both hands and a sorry look; Anne turns from the sink to face him.
- 4.80–7.50 s: Anne puts her hands on the heart too; they hold it together between them. Close-up on the heart: the bandages cover some holes, but many small dark holes still remain — forgiven, but the marks stay.
- 7.50–8.00 s: Hold still and quiet. End at 8.00 seconds.'''
_b4[3].update(t="Kalbe yara bandı, kalbi birlikte tutma (final)", tr="Baba kalbin deliklerine yara bandı yapıştırır, kalbi anneye uzatır; ikisi kalbi birlikte tutar. Yakın plan: bantlar var ama delikler duruyor. (Filtre nedeniyle arkadan sarılma çıkarıldı.)")

# B5: frames-to-video K1 + new side-wall layout
_b5 = _ep(5)
_b5["note"] = "K1 'Kareden videoya' (Frames to Video) ile üretilir: önce aşağıdaki 2 EK REFERANS promptuyla Gemini'de başlangıç + bitiş karesini üret, Flow'da başlangıç/bitiş karesine koy, K1 promptunu yapıştır. Çıktı sayısı 1. K2 ve K3 Uzat."
_b5["refs"] = [
 dict(id="ref-b5-start", t="K1 BAŞLANGIÇ karesi (Gemini · anne.jpeg + cocuk.jpeg yükle)", p='''Create ONE vertical 9:16 image in 3D Pixar/Disney style. Dim cool-blue evening children's bedroom, wooden parquet floor, moonlit window, toys on the floor. Side view like a stage: Anne (anne.jpeg, grown woman in her thirties, mustard cable-knit sweater, cream pants, cream bow) stands on the LEFT third facing right, with a big exaggerated cartoon temper: red face, eyebrows slammed down, steam puffs from her ears, small cartoon flames above her hair, one hand on hip, pointing across. Her toddler daughter (cocuk.jpeg, about 50 cm, head below Anne's knee, curly golden hair, yellow clips, cream cardigan, white socks) stands on the RIGHT third facing left, hugging a grey plush bunny, sad trembling lip. The CENTER of the floor between them is empty. Only these two characters. No text.'''),
 dict(id="ref-b5-end", t="K1 BİTİŞ karesi (Gemini · başlangıç görselini de yükle)", p='''Same exact room, same camera angle, same two characters in the same places as the uploaded image. Now a tall grey stone-block wall stands in the EMPTY CENTER between them, from floor to ceiling, splitting the image into a left half with Anne and a right half with the toddler. Anne's flames are small, her face turning from angry to shocked, one hand reaching toward the wall. The toddler leans sadly against her side of the wall holding her bunny. Exactly one toddler. No text.'''),
 dict(id="ref-buyuk", t="Büyümüş kız + 2 torun (opsiyonel)", p=GROWN_REF)]
_b5c = _b5["clips"]
_b5c[0]["raw"] = '''One continuous take, no cuts, the camera stays still. A poetic Pixar-style metaphor about impatience in parenting. The mother, a grown woman, grumbles with a big cartoon temper: steam puffs from her ears, cartoon flames above her hair, pointing, mouth moving fast in a muffled "blah-blah" grumble. With each grumble heavy grey stone blocks slam up one row at a time from the empty floor between her and her toddler — THUD, THUD, THUD — stacking into a tall wall that rises to the ceiling and separates them. The toddler hugs her grey plush bunny and leans sadly against her side of the wall. As the wall finishes, the mother's flames shrink, her angry face softens into shock and regret, and she reaches one hand toward the wall. Natural real-time speed, no slow motion. No words, no music; only grumble sounds, stone thuds, then silence. 3D Pixar style, vertical 9:16. End at 8.00 seconds.'''
_b5c[0]["imgs"]="KAREDEN VİDEOYA: başlangıç karesi + bitiş karesi (Gemini'de üretilen, yukarıdaki EK REFERANS)"
_b5c[0].update(t="Öfkeli anne, aralarına örülen taş duvar (KAREDEN VİDEOYA)", loc="Loş mavi çocuk odası (yan açı, duvar ortada)",
               tr="Başlangıç karesi: öfkeli anne solda, tavşanlı çocuk sağda. Bitiş karesi: aralarında tavana kadar taş duvar. Flow ikisinin arasını doldurur.")
_b5c[1]["raw"] = '''EXTEND — continue seamlessly from the exact last frame: same room, same camera position, same stone wall in the center, the mother on the left side of the wall. One continuous take, no cuts. The mother, a grown woman, realizes what she did: her face fills with regret, hands to her mouth. Then she grabs the heavy grey stone blocks of the wall with both hands and pulls them out one by one, dropping them to the floor, working harder and harder. While she keeps pulling, years pass in one seamless poetic transformation without any cut: her chestnut hair slowly turns silver-grey and gentle wrinkles appear on her face; she stays the same person in the same mustard sweater. Warm golden light begins to glow through the cracks of the wall. The camera slowly moves a little closer to her face. Natural real-time speed, no slow motion. No words, no music; only stone scraping, blocks thudding on the wooden floor, tired breaths. 3D Pixar style, vertical 9:16. End at 8.00 seconds.'''
_b5c[2]["raw"] = '''EXTEND — continue seamlessly from the exact last frame: same room, same camera, the now silver-haired older mother on the left side of the wall. One continuous take, no cuts. The last stone blocks tumble down and a wide opening appears in the center of the wall. Through it, on the other side, warm golden sunlight fills a cozy living room: the mother's daughter is now a grown-up young woman (about 28, curly golden-light-brown hair, soft yellow cardigan) sitting on the floor hugging her own two small children — a little boy in a red sweater and a little girl with a pink bow — and the same old grey plush bunny. The older mother slowly reaches one hand toward them with a hopeful face. The grown daughter looks up, her smile fades, and she calmly raises her open palm toward her mother — a quiet "stop". The camera gently moves to a close-up of the older mother's face: her lips press together and a single tear rolls down her cheek. Natural real-time speed, no slow motion. No words, no music; only falling stones, soft distant children's laughter, then silence. 3D Pixar style, vertical 9:16. End at 8.00 seconds.'''
_b5["capcut"] = "Orijinal 20.2 sn. K1 8 + K2 8 (ilk 1 sn kırp) + K3 8 ≈ 23 sn. Taş sesleri + hüzünlü keman; final yakın planda müzik dursun."

# ===== OVERRIDES 2 (filter: no bed scenes with women/children, B6-K5 mask, B7 rework) =====
_c = _ep(3)["clips"][1]
_c.update(t="Anne kanepede uyuyakalır, anneanne üstünü örter", loc="Güneşli salon, krem kanepe",
  tr="Anne salondaki kanepeye oturur, başı düşer, yana yaslanıp uyuyakalır. Anneanne gelip üstüne battaniye örter. (Filtre nedeniyle yatak odası yerine salon.)",
  env="Bright cozy Turkish living room in afternoon sunlight: a cream fabric sofa with floral cushions, a folded cream knit blanket on its arm, lace curtains, a small side table with a copper vase of pink flowers, a red patterned rug. Anne, fully dressed in her mustard sweater, sits on the sofa in the center.",
  cam="Static medium-wide shot, the whole sofa visible.",
  move="Anne only sits and then leans sideways onto the sofa cushions. Anneanne enters from SCREEN LEFT, takes two steps to the sofa and stays there.",
  beats=[("0.00–1.80 s", "Anne sits on the sofa, tired, rubs her eyes, head nodding."),
         ("1.80–3.00 s", "She leans sideways onto the sofa cushions and falls asleep sitting, still fully dressed."),
         ("3.00–5.60 s", "Anneanne walks in from SCREEN LEFT and gently spreads the cream knit blanket over Anne, smiling tenderly.")],
  end="5.60", dur=6)

_b7 = _ep(7); _k = _b7["clips"]
_b7["cover"] = cover("GECE ÇÖZÜMÜ", "BULUNDU", "lime-green-to-yellow gradient", "bright orange gradient",
   "Cozy lamp-lit bedroom, funny slapstick mood: big burly Baba in a grey t-shirt sleeps under a grey blanket with a silly blissful smile; at the FOOT of the bed his wife Anne (grown woman, mustard sweater) grins mischievously, holding a long shiny silver flexible air duct whose end is tucked under the blanket at his feet; the other end leads to the open window.",
   "baba.jpeg = Baba, anne.jpeg = Anne")
_k[0].update(
  tr="Baba yatağa uzanıp yorganı çeker, anında horlayarak uyur. Anne yaramaz bir gülümsemeyle gümüş havalandırma hortumunun ucunu yatağın AYAK ucundan yorganın altına sokar. (Filtre nedeniyle pijama/bel kısmı çıkarıldı.)",
  mood="cheeky, funny slapstick comedy about a married couple in their thirties.",
  env="Cozy lamp-lit bedroom in the evening with warm bedside lamps, beige curtains, a big bed with a grey blanket, and a large window showing a starry night city on SCREEN RIGHT. Baba wears a grey t-shirt; Anne wears her mustard sweater and cream pants. Anne stands at the FOOT of the bed holding a long thick shiny silver flexible aluminum air duct.",
  cam="Static medium-wide shot, the whole bed visible.",
  sfx="a big cozy yawn, a mattress creak, a funny cartoon snore, crinkly aluminum duct sounds",
  gaze="Baba closes his eyes and smiles in his sleep; Anne glances at him with a mischievous comic grin.",
  move="Baba lies down on the bed in place. Anne stays at the foot of the bed, only bending and using her arms.",
  cextra="Light family comedy, both fully dressed.",
  beats=[("0.00–2.60 s", "Baba yawns hugely, lies down on the bed and pulls the grey blanket up to his chest."),
         ("2.60–4.20 s", "He instantly falls asleep with a silly blissful smile and a funny cartoon snore."),
         ("4.20–7.50 s", "At the foot of the bed Anne lifts the blanket edge near his feet and tucks one end of the silver duct under it, grinning mischievously; Baba keeps snoring.")])
_k[1].update(env="Same bedroom; Anne carries the other end of the silver duct to the large window on SCREEN RIGHT. Outside: a quiet night street with palm trees, lamp posts and houses with lit windows.",
  cextra="Light family comedy.")

_c = _ep(6)["clips"][4]
_c["raw"] = '''Environment: Raw, silent midnight vulnerability. A dark bedroom in deep blue moonlight. Baba, a big burly grown man in an olive-green waffle-knit henley, sits upright alone in bed under a navy blanket. On his face he wears the SAME mask as in the bathroom scene: a full-face mask that is an exact copy of his own face — same light-brown hair line, same FULL light-brown beard — with a big frozen open-mouth grin. While he wears it, he looks exactly like himself grinning widely, with his full beard. Frontal composition, Baba centered. 3D Pixar/Disney animated feature style, cinematic moonlight, vertical 9:16. No text, no subtitles, no watermark.

Camera movement: One continuous take, no cuts. Frontal medium shot; one smooth natural push-in to a medium close-up as the mask comes down. Natural real-time speed, no slow motion, no jumps.

Dialogue pacing: No spoken words, no music. Only sound effects: deep night silence, a heavy shaky exhale, one quiet sniff. Final 0.4 seconds quiet.

Height rule: Baba (baba.jpeg) is a tall, big, broad-shouldered grown man. He stays the same size the whole clip.

Characters: Upload baba.jpeg as a visual character reference. Baba: EXACT face from the reference — short light-brown hair with side part, full trimmed light-brown beard, thick brows, warm brown eyes, olive-green waffle-knit henley. Same man before and after the mask. The mask is a hollow, lifeless prop: its grin is frozen and NEVER changes, its eye holes are EMPTY (no eyes inside the mask once it is off), it never blinks, never moves, never looks sad. Baba stays seated in bed; only his arms and hands move.

Gaze: Baba's red-rimmed teary eyes look down at the grinning mask in his hands. He never looks into the camera.

Timing and dialogue: One continuous take, no words:
- 0.00–1.60 s: Baba sits still, his face looking like a huge happy bearded grin (the mask); he raises both hands to its edges.
- 1.60–3.60 s: He peels the mask off and lowers it to his chest, revealing his real tired, heartbroken face underneath: sad brows, red-rimmed eyes, same full beard.
- 3.60–5.60 s: Tears roll down his bearded cheeks as he stares at the hollow mask in his hands: its frozen grin and empty eye holes stay exactly the same.
- 5.60–6.00 s: Hold still and quiet. End at 6.00 seconds.'''

_c = _ep(10)["clips"][0]
_c.update(mood="wholesome, sweet family bedtime moment.",
  env="Enchanting warm storybook nursery: dark navy wallpaper with trees, pears, birds and a crescent moon; a glowing pink lotus-flower ceiling lamp; a carved wooden bed with a big cream quilt; a bedside lamp and a white ceramic bunny; a fluffy white lamb plush on the rug. Cocuk, fully dressed in a cozy long-sleeve pink sleep outfit with small white bunny prints, lies on her side on top of the quilt in the middle of the bed, hugging a small plush lamb.",
  cextra="Wholesome family bedtime scene, the toddler is alone and safe, fully dressed.")
