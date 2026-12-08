# Finds where each narration line starts by snapping text-length estimates to detected pauses.
# usage: python timing.py narration.mp3 > timings.json
import json, re, subprocess, sys

LINES = [
    "Asansörün panelinde on üçüncü kat yoktu. Ama kapı orada açıldı.",
    "Sen de olsan önce yanlış gördüğünü düşünürdün.",
    "Paneli tekrar kontrol ediyorsun: on ikiden sonra on dört geliyor.",
    "Kapılar açılıyor.",
    "Karşında uzun bir koridor var, iki yanındaki bütün kapılarda aynı numara: on üç.",
    "Koridorun sonunda kırmızı ışıklı, aralık bir kapı duruyor. İçeride bir siluet kıpırdıyor.",
    "Panikle kapat düğmesine basıyorsun. Parmağın ter içinde, kapı kapanmıyor.",
    "Ama asıl korkunç olan gözüne yansıyan görüntü: o siluet artık kapının önünde değil, koridorun ortasında ve sana doğru geliyor.",
    "Kapı kapanırsa kurtulur musun, yoksa onu da içeri mi alırsın? İnerdim mi, kaçardım mı? Yorumlara yaz.",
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
gec = lines[7]["start"]
assert all(lines[k]["start"] < lines[k + 1]["start"] for k in range(len(lines) - 1)), lines
print(json.dumps({"dur": round(dur, 3), "gec": round(gec, 3), "lines": lines}, ensure_ascii=False, indent=1))
