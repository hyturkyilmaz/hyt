"""Tek parça seslendirmeyi bölümlere ayırır ve build-reels.py için zamanlama.json yazar.

Seslendiren kişi bölümler arasında ~1 sn durur. Sessizlikler bulunur, en uzun
N-1 sessizlik bölüm sınırı kabul edilir. Baştaki sessizlik kırpılır.

Kullanım:
  python3 icerik/araclar/ses-zamanla.py kayit.m4a senaryo.json cikti_klasoru
Çıktı: cikti_klasoru/ses.wav (48 kHz mono, kırpılmış) ve zamanlama.json
"""
import json
import os
import re
import subprocess
import sys

kayit, senaryo, cikis = sys.argv[1:4]
os.makedirs(cikis, exist_ok=True)
n = len(json.load(open(senaryo, encoding="utf-8"))["bolumler"])
ham = os.path.join(cikis, "ham.wav")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", kayit, "-ac", "1", "-ar", "48000",
                "-af", "highpass=f=80", ham], check=True)


def sessizlikler(esik, min_sure):
    out = subprocess.run(["ffmpeg", "-i", ham, "-af", f"silencedetect=noise={esik}dB:d={min_sure}",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    bas = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]
    son = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
    return list(zip(bas, son + [None] * (len(bas) - len(son))))


toplam = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                               "-of", "csv=p=0", ham], capture_output=True, text=True).stdout)
for esik in (-35, -32, -30, -38, -40, -28):
    s = sessizlikler(esik, 0.45)
    # baştaki ve sondaki sessizlik
    konusma_bas = s[0][1] if s and s[0][0] < 0.05 and s[0][1] else 0.0
    konusma_son = s[-1][0] if s and s[-1][1] is None else toplam
    ic = [(a, b) for a, b in s if b and a > konusma_bas + 0.1 and b < konusma_son - 0.1]
    if len(ic) >= n - 1:
        break
else:
    sys.exit(f"Bölüm arası {n - 1} duraklama bulunamadı (bulunan {len(ic)}). "
             "Bölümler arasında 1 saniye durarak yeniden kaydet.")

sinir = sorted(sorted(ic, key=lambda x: x[1] - x[0], reverse=True)[:n - 1])
kes = max(0.0, konusma_bas - 0.2)
baslar = [konusma_bas] + [b for _, b in sinir]
sonlar = [a for a, _ in sinir] + [konusma_son]
ses = os.path.join(cikis, "ses.wav")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{kes:.3f}", "-i", ham,
                "-t", f"{konusma_son - kes + 0.6:.3f}", ses], check=True)
ids = [b["id"] for b in json.load(open(senaryo, encoding="utf-8"))["bolumler"]]
z = {"bolumler": [{"id": i, "bas": round(b - kes, 3), "sure": round(e - b, 3)}
                  for i, b, e in zip(ids, baslar, sonlar)]}
json.dump(z, open(os.path.join(cikis, "zamanlama.json"), "w"), indent=1)
for b in z["bolumler"]:
    print(b["id"], f'{b["bas"]:6.2f}s  {b["sure"]:5.2f}s')
print("ses:", ses)
