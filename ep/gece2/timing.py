# Finds where each narration line starts by snapping text-length estimates to detected pauses.
# usage: python timing.py narration.mp3 > timings.json
import json, re, subprocess, sys

LINES = [
    "Çoğunluğunuz gidelim dedi… ve gittim.",
    "Saat ikiyi kırk geçiyordu. Kimseye söylemedim.",
    "Eski Liman Caddesi bomboştu. Sadece bir lamba yanıyordu.",
    "On üç numara. Bodrum katın kapısı… aralıktı.",
    "İçerisi buz gibiydi. Her şeyin üstü örtülmüştü.",
    "Duvarlar… aynı saatle doluydu. Ve ortada tek bir kelime.",
    "Biraz ileride… başka bir yazı daha.",
    "Masada bir telefon vardı. Ve çalıyordu.",
    "Açtım. Kendi sesimi duydum. Geç kaldın.",
    "Ama ses telefondan gelmiyordu… arkamdan geliyordu.",
    "Arkama bakayım mı… kaçayım mı? Yorumlara yaz, en çok seçilenle üçüncü bölümü çekiyoruz.",
]
mp3 = sys.argv[1]
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp3]))
log = subprocess.run(["ffmpeg", "-i", mp3, "-af", "silencedetect=n=-35dB:d=0.25", "-f", "null", "-"], capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
gaps = [(s, e) for s, e in zip(st, en) if s > 0.3]
w = [len(l) + 12 for l in LINES]; tot = sum(w)
starts, acc, used = [0.0], 0, set()
for k in range(1, len(LINES)):
    acc += w[k - 1]; est = dur * acc / tot
    cand = [(abs((s + e) / 2 - est), j) for j, (s, e) in enumerate(gaps) if j not in used and (s + e) / 2 > starts[-1] + 0.8]
    if cand and min(cand)[0] < 2.5:
        j = min(cand)[1]; used.add(j); starts.append(gaps[j][1] - 0.05)  # cut just before the next line speaks
    else:
        starts.append(est)
lines = [{"text": LINES[k], "start": round(starts[k], 3), "end": round(starts[k + 1] if k + 1 < len(LINES) else dur, 3)} for k in range(len(LINES))]
l8 = lines[8]; gec = l8["start"] + (l8["end"] - l8["start"]) * 0.62
inner = [g for g in gaps if l8["start"] < g[1] < l8["end"]]
if inner: gec = inner[-1][1]
assert all(lines[k]["start"] < lines[k + 1]["start"] for k in range(len(lines) - 1)), lines
print(json.dumps({"dur": round(dur, 3), "gec": round(gec, 3), "lines": lines}, ensure_ascii=False, indent=1))
