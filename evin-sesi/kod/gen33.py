import html

STYLE = ("3D Pixar/Disney stylized feature-film animation, warm cinematic lighting, soft subsurface skin, rich fabric and hair textures, "
         "vertical 9:16. Every character is rendered in the SAME 3D Pixar style (reference photos are for identity only, never for photo style). "
         "NO photorealistic humans, NO text, NO subtitles, NO logos, NO watermark, NO floating tags.")

CAM_BASE = ("ONE CONTINUOUS TAKE — ZERO cuts, ZERO jump cuts, ZERO angle jumps, ZERO teleportation, ZERO morphing, ZERO flicker. "
            "REAL-TIME NORMAL SPEED: every action happens at natural brisk everyday speed — NEVER slow-motion, NEVER sluggish or floaty movement. "
            "Camera motion is smooth and stabilized; it never shakes, never jumps, never reveals new rooms or invents props. ")

SILENT = ("NO speech, NO words, NO dialogue in any language, NO singing, NO music (music is added later in editing), NO subtitles. "
          "Generate ONLY these natural sound effects: ")

H = {
 "baba": "Baba (baba.jpeg) is 190 cm tall and BIG-BODIED: a heavy, burly, bear-like man with very wide shoulders, thick arms, a broad barrel chest and huge hands — massive and wide, not slim.",
 "anne": "Anne (anne.jpeg) is an ADULT married woman, about 30 years old, Baba's wife and a mother — short (152 cm) and petite but clearly a grown woman; standing next to Baba the top of her head reaches only his chest/shoulder line and he is about twice her width.",
 "cocuk": "Çocuk (cocuk.jpeg) is a TINY 50 cm chubby baby-toddler — when standing she reaches only an adult's knee; in Baba's arms she fits easily on one forearm; NEVER a big 3–5 year-old child.",
 "anneanne": "Anneanne is a short, soft, round 150 cm elderly woman, about Anne's height.",
}
H_END = ("All characters stand on the same ground plane at true scale. Sizes and body proportions NEVER change during the clip; "
         "camera motion never stretches, shrinks or enlarges anyone.")

C = {
 "baba": "@Baba (baba.jpeg): EXACT face from reference — short light-brown hair with side part, full trimmed light-brown beard, thick brows, warm brown eyes, olive-green waffle-knit henley with sleeves pushed up, dark charcoal jeans, brown leather work boots.",
 "anne": "@Anne (anne.jpeg): EXACT face from reference — ADULT woman about 30 years old, mature grown-up proportions, long wavy chestnut-brown hair half-up with a big cream fabric bow, big brown eyes, light freckles, small gold hoop earrings, mustard-yellow cable-knit sweater, cream wide lounge pants, cream fuzzy slippers.",
 "cocuk": "@Cocuk (cocuk.jpeg): EXACT face from reference — chubby baby girl, short curly golden-light-brown hair with two small yellow hair clips on her left side, big blue-green eyes, rosy cheeks, two tiny front teeth, cream cable-knit cardigan over a coral-peach bodysuit, white socks.",
 "anneanne": "@Anneanne (no image — keep this exact description every clip): kind elderly Turkish grandmother, round soft face, gentle wrinkles, rosy cheeks, cream headscarf with small brown floral dots loosely tied showing grey hair at the front, plum-purple knit cardigan over a cream blouse, long dark-brown skirt.",
}
IDENT = "Each character keeps his/her EXACT registered face, hair and outfit in every frame; NEVER swap or merge faces, hair or clothes between characters. NEVER add extra people."

SIMPLE_H = {
 "baba": "Baba (baba.jpeg) is a tall, big, broad-shouldered grown man, about 190 cm.",
 "anne_b": "Anne (anne.jpeg) is a grown woman in her thirties, his wife, a little shorter than him (152 cm).",
 "anne": "Anne (anne.jpeg) is a grown woman in her thirties, 152 cm, normal adult proportions.",
 "cocuk": "Cocuk (cocuk.jpeg) is their very small toddler daughter, about 50 cm.",
 "anneanne": "Anneanne is an elderly grandmother, about 150 cm.",
 "dede": "Dede is an elderly grandfather, about 170 cm.",
}
SIMPLE_C = {
 "baba": "Baba: short light-brown hair with side part, full trimmed light-brown beard, thick brows, warm brown eyes; default outfit olive-green waffle-knit henley, dark jeans, brown boots (unless the Environment describes other clothes).",
 "anne": "Anne: grown woman in her thirties, long wavy chestnut-brown hair with a cream bow, gold hoop earrings; default outfit mustard cable-knit sweater, cream pants (unless the Environment describes other clothes).",
 "cocuk": "Cocuk: toddler girl, curly golden-light-brown hair with two small yellow clips, big blue-green eyes, rosy cheeks; default outfit cream knit cardigan, white socks (unless the Environment describes other clothes).",
 "anneanne": "Anneanne (no image, keep this description): kind elderly grandmother, round soft face, gentle wrinkles, cream headscarf with small brown floral dots, plum-purple knit cardigan, long dark-brown skirt.",
 "dede": "Dede (no image, keep this description): kind elderly grandfather, bald top with white tufts of hair, round glasses, white mustache, green knit vest over a checked shirt, brown trousers.",
}

def clip_prompt(c):
    if c.get("raw"):  # hand-written filter-safe prompt
        return c["raw"].strip()
    chars, dur = c["chars"], c.get("dur", 8)
    env = c["env"]
    if c["mode"] == "ext":
        env = f"EXTEND — continue seamlessly from the exact last frame of {c['from']}: same place, same light, same camera position, same people and props. " + env
    mood = f"{c['mood'][0].upper()}{c['mood'][1:]} " if c.get("mood") else ""
    hs = [SIMPLE_H["anne_b" if k == "anne" and "baba" in chars else k] for k in chars]
    special = "SPECIAL" in c.get("hextra", "")
    hs = " ".join(hs) + (" " + c["hextra"] if c.get("hextra") else "") + ("" if special else " Everyone stays the same size the whole clip.")
    if c["mode"] == "new":
        refs = [k + ".jpeg" for k in chars if k not in ("anneanne", "dede")]
        cs = f"Upload {', '.join(refs)} as visual character references. " if refs else ""
    else:
        cs = "Same characters as in the previous frame, same faces and outfits. "
    cs += " ".join(SIMPLE_C[k] for k in chars) + (" Keep exact faces; nobody else appears. " if chars else "No full characters appear in this shot; only what the Environment describes. ")
    if not chars:
        hs = "No characters in this shot; objects keep realistic scale."
    cs += (c.get("cextra", "") + " ") + c["move"]
    beats = "\n".join(f"- {t}: {d}" for t, d in c["beats"])
    beats += f"\n- {c['end']}–{dur:.2f} s: Hold still and quiet. End at {dur:.2f} seconds."
    return (f"Environment: {mood}{env} 3D Pixar/Disney animated feature style, warm cinematic lighting, vertical 9:16. No text, no subtitles, no watermark.\n\n"
            f"Camera movement: One continuous take, no cuts. {c['cam']} Natural real-time speed, no slow motion, no jumps.\n\n"
            f"Dialogue pacing: No spoken words, no music. Only sound effects: {c['sfx']}. Final 0.4 seconds quiet.\n\n"
            f"Height rule: {hs}\n\n"
            f"Characters: {cs.strip()}\n\n"
            f"Gaze: {c['gaze']} Nobody looks into the camera.\n\n"
            f"Timing and dialogue: One continuous take, no words:\n{beats}")

def clip_prompt_old(c):
    if c.get("raw"):  # hand-written filter-safe prompt
        return c["raw"].strip()
    chars = c["chars"]
    hend = H_END
    if "SPECIAL" in c.get("hextra", ""):  # B8 shrink scenes: the special rule overrides the fixed-size lock
        hend = "Apart from the SPECIAL size rule above, nobody's size or proportions change; same ground plane, true scale."
    hl = [H[k] for k in chars]
    if "baba" not in chars:  # don't mention absent Baba
        hl = [h.split(";")[0] + "." if h.startswith(("Anne ", "Çocuk")) else h for h in hl]
    hs = " ".join(hl) + " " + c.get("hextra", "") + " " + hend
    if c["mode"] == "new":
        refs = [k + ".jpeg" for k in chars if k not in ("anneanne", "dede")]
        cs = f"Upload {', '.join(refs)} as visual-only character references. " if refs else ""
    else:
        cs = "EXTEND mode — characters continue exactly as they appear in the previous clip's final frame. "
    cs += " ".join(C[k] for k in chars) + " " + c.get("cextra", "") + " " + IDENT
    cs += " CHARACTER MOVEMENT LOCK — ABSOLUTE: " + c["move"] + " No sliding, drifting, teleporting, passing through furniture, or sudden position jumps."
    env = c["env"]
    if c["mode"] == "ext":
        env = (f"EXTEND — continue SEAMLESSLY from the exact last frame of {c['from']}: same place, same light, same camera position and lens, "
               "same character positions and props. " + env)
    beats = "\n".join(f"- {t}: {d}" for t, d in c["beats"])
    dur = c.get("dur", 8)
    beats += f"\n- {c['end']}–{dur:.2f} s: Hold the final frame steady and quiet. END EXACTLY AT {dur:.2f} SECONDS."
    mood = f"SCENE MOOD — TOP PRIORITY: {c['mood']} " if c.get("mood") else ""
    return (f"Environment: {mood}{env} {STYLE}\n\n"
            f"Camera movement: {CAM_BASE}{c['cam']}\n\n"
            f"Dialogue pacing: {SILENT}{c['sfx']}. Keep the final 0.5 seconds quiet.\n\n"
            f"Height rule: HEIGHT AND BODY LOCK — ABSOLUTE: {hs.strip()}\n\n"
            f"Characters: {cs.strip()}\n\n"
            f"Gaze: {c['gaze']} Nobody looks into the camera lens.\n\n"
            f"Timing and dialogue: ONE CONTINUOUS TAKE, NO CUTS, NO SPOKEN WORDS:\n{beats}")

from episodes33 import EPS

def esc(s): return html.escape(s, quote=False)

NAMES = {"baba": "Baba", "anne": "Anne", "cocuk": "Çocuk", "anneanne": "Anneanne", "dede": "Dede"}
out = ["""<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>@evin.sesi — 33 Bölüm Google Flow (viral uyarlama)</title><style>
body{font:15px system-ui,sans-serif;background:#121212;color:#f3f3f3;margin:auto;max-width:1100px;padding:16px;line-height:1.55}
h1{font-size:clamp(22px,5vw,32px);margin:0 0 4px}.info{background:#222;border:1px solid #444;border-radius:10px;padding:14px;margin:14px 0}
.ep{background:#1d2a1d;border:1px solid #3d6b3d;border-radius:12px;padding:14px;margin:34px 0 10px}.ep h2{margin:0 0 4px;font-size:21px}
.box{background:#1c1c1c;border:1px solid #3c3c3c;border-radius:12px;margin:14px 0;overflow:hidden}.head{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:13px;flex-wrap:wrap}
h3{font-size:17px;margin:4px 0}.r{font-size:14px;margin:4px 0;color:#ddd}.tag{display:inline-block;border-radius:6px;padding:2px 8px;font-weight:700;font-size:13px;color:#fff}
.new{background:#3b5bdb}.ext{background:#e8590c}.cov{background:#ae3ec9}.cap{background:#2f9e44}
button{background:#f8e083;color:#111;border:0;border-radius:10px;padding:12px 15px;font-weight:750;font-size:15px;cursor:pointer}button:active{background:#a8dfaa}
details{background:#333}summary{cursor:pointer;padding:11px 14px;font-weight:600}pre{white-space:pre-wrap;overflow-wrap:anywhere;font:13px/1.6 ui-monospace,monospace;padding:16px;margin:0;color:#fafafa;background:#2b2b2b}
.note{background:#2a2418;border-left:4px solid #f8e083;padding:8px 12px;margin:8px 0;font-size:14px}
.epd{background:#1d2a1d;border:2px solid #3d6b3d;border-radius:12px;margin:14px 0;padding:0 10px}.epd>summary{font-size:20px;font-weight:800;padding:16px 6px;list-style:none}.epd>summary span{display:block;font-size:13px;font-weight:600;color:#bce7b5}.epd[open]>summary{border-bottom:1px solid #3d6b3d}.epd .ep{margin:12px 0}
#status{position:sticky;top:0;color:#bce7b5;min-height:22px;font-weight:700;background:#121212;z-index:2}@media(max-width:540px){button{width:100%}}
</style></head><body>
<h1>@EVİN.SESİ — 33 BÖLÜM GOOGLE FLOW (viral videolara birebir · v1)</h1>
<div class="info"><b>KURALLAR</b><br>
• Her bölüm başında: <b>Kapak (Gemini)</b> + <b>Paylaşım metni</b>, sonra klipler.<br>
• Klip süresi her klipte <b>⏱ sarı satırda</b> yazar (4 / 6 / 8 sn) — Flow'da süreyi ona göre seç. <b>Uzat</b> klipleri hep 8 sn çıkar, sarı satırdaki kadarını kullan. 7 başlık: Environment · Camera movement · Dialogue pacing · Height rule · Characters · Gaze · Timing.<br>
• <span class="tag new">YENİ ÜRETİM</span> = Flow'da yeni klip, listelenen görselleri yükle. <span class="tag ext">UZAT</span> = önceki klibin üstünde <b>Extend</b>; görsel yükleme yok, sadece promptu yapıştır.<br>
• Mekân değişince YENİ ÜRETİM → CapCut'ta birleştir. Aynı mekân/an devam ediyorsa UZAT (sıfır ışınlanma).<br>
• <b>Boy kilidi:</b> Baba 190 cm İRİ/geniş · Anne 152 cm minyon · Çocuk 50 cm minik bebek.<br>
• Konuşma YOK; Flow sadece doğal efekt/bebek sesi üretir. Müzik CapCut'ta. Ağır çekim YOK.<br>
• Kısa sahneler orijinal videoların sahne kesmelerine göre ölçüldü; bölüm kutusunda toplam üretim → video süresi yazar.<br>• Filtre için: çıktı sayısı <b>1</b>; reddedilen üretim kredi düşmez.<br>
• Yaşlı çift videoları Baba + Anne'ye uyarlandı; Anneanne/Dede/yan karakterlerin görseli yok, promptta tarifle gelir.<br>
• Model: Veo 3.1 Fast (kredi yetiyorsa Quality daha iyi tutar).</div>
<p id="status" aria-live="polite"></p>"""]

for e in EPS:
    n = e["n"]
    out.append(f'<details class="epd" id="ep-{n}"><summary>BÖLÜM {n} — {esc(e["title"])}<span>{len(e["clips"])} klip · üret {sum(c.get("dur", 8) for c in e["clips"])} sn → video {sum(c["use"] for c in e["clips"]):g} sn · dokun, aç</span></summary>'
               f'<div class="ep"><div class="r">Kaynak: {e["src"]} · {esc(e["meta"])}</div>'
               f'<div class="note"><b>CapCut:</b> {esc(e["capcut"])}</div>' + (f'<div class="note"><b>Not:</b> {esc(e["note"])}</div>' if e.get("note") else "") + '</div>')
    cid, capid = f"cover-{n}", f"cap-{n}"
    out.append(f'<div class="box"><div class="head"><div><span class="tag cov">KAPAK · GEMINI</span><h3>Kapak yazısı: {esc(e["cover_text"])}</h3>'
               f'<div class="r">Gemini\'ye yükle: {e["cover_refs"]}</div></div><button onclick="cp(\'{cid}\')">KAPAK PROMPTU</button></div>'
               f'<details><summary>Kapak promptu</summary><pre id="{cid}">{esc(e["cover"])}</pre></details></div>')
    out.append(f'<div class="box"><div class="head"><div><span class="tag cap">PAYLAŞIM METNİ</span><h3>Instagram açıklaması</h3></div>'
               f'<button onclick="cp(\'{capid}\')">AÇIKLAMAYI KOPYALA</button></div><details><summary>Metni gör</summary><pre id="{capid}">{esc(e["caption"])}</pre></details></div>')
    for x in e.get("refs", []):
        out.append(f'<div class="box"><div class="head"><div><span class="tag cov">EK REFERANS · GEMINI (opsiyonel)</span><h3>{esc(x["t"])}</h3></div>'
                   f'<button onclick="cp(\'{x["id"]}\')">KOPYALA</button></div><details><summary>Prompt</summary><pre id="{x["id"]}">{esc(x["p"])}</pre></details></div>')
    for i, c in enumerate(e["clips"], 1):
        pid = f"p-{n}-{i}"
        tag = '<span class="tag new">YENİ ÜRETİM</span>' if c["mode"] == "new" else f'<span class="tag ext">UZAT (EXTEND) — {c["from"]}\'den</span>'
        imgs = c.get("imgs") or ((", ".join(k + ".jpeg" for k in c["chars"] if k not in ("anneanne", "dede")) or "yok") if c["mode"] == "new" else "YOK (Extend — önceki klip üstünde)")
        cast = ", ".join(NAMES[k] for k in c["chars"]) + (" + " + c["castx"] if c.get("castx") else "")
        out.append(f'<section class="box"><div class="head"><div>{tag}<h3>B{n} · K{i} — {esc(c["t"])}</h3>'
                   f'<div class="r"><b>Mekân:</b> {esc(c["loc"])}</div><div class="r"><b>Yüklenecek görseller:</b> {imgs}</div>'
                   f'<div class="r" style="color:#f8e083"><b>⏱ Flow\'da üret: {c.get("dur", 8)} sn · CapCut\'ta kullan: {c["use"]:g} sn</b></div><div class="r"><b>Sahnede:</b> {esc(cast)}</div><div class="r"><b>Kaynak videoda:</b> {esc(c["ref"])}</div></div>'
                   f'<button onclick="cp(\'{pid}\')">PROMPTU KOPYALA</button></div>'
                   f'<details><summary>Sahne notu + Flow promptu</summary><pre>Sahne: {esc(c["tr"])}</pre><pre id="{pid}">{esc(clip_prompt(c))}</pre></details></section>')
    out.append('</details>')

out.append("""<script>async function cp(id){const t=document.getElementById(id).textContent;const s=document.getElementById('status');
try{await navigator.clipboard.writeText(t);s.textContent='Kopyalandı ✓'}catch(e){const a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();
const ok=document.execCommand('copy');a.remove();s.textContent=ok?'Kopyalandı ✓':'Kopyalanamadı; uzun basıp kopyala.'}}</script></body></html>""")

open("/home/claude/out/Evin_Sesi_33_Bolum_Flow.html", "w").write("\n".join(out))

# self-check
total = 0
for e in EPS:
    assert e["cover"] and e["caption"]
    for c in e["clips"]:
        p = clip_prompt(c); total += 1
        for h in ([] if c.get("raw") else ["Environment:", "Camera movement:", "Dialogue pacing:", "Height rule:", "Characters:", "Gaze:", "Timing and dialogue:"]):
            assert p.count(h) == 1, (e["n"], h)
        assert "no slow motion" in p.lower() and "seconds" in p
        assert c["mode"] == "new" or c.get("from")
        assert float(c["end"].split()[0]) <= 7.6
print("eps", len(EPS), "clips", total)
