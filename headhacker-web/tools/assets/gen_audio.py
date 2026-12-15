"""HeadHacker — generator audio K01–K11 (sintesis numpy → WAV 16-bit).

Jalankan:  python tools/assets/gen_audio.py
Output:    public/headhacker/audio/hh_audio_<nama>_v01.wav
Catatan:   ffmpeg tidak terpasang di mesin build, jadi format OGG/Opus belum dibuat (lihat manifest: WAV dulu).
           Loop: ujung awal/akhir dibuat fade 10–20 ms agar tidak klik; puncak dinormalkan ke target dBFS.
Level:     SFX 0,4 · ambient 0,25 · BGM 0,2 (diatur di pemutar, bukan di berkas).
"""
import json
import os
import wave
import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "public", "headhacker", "audio")
os.makedirs(OUT, exist_ok=True)
SR = 44100
rng = np.random.default_rng(42)
MAN = []


def t(dur):
    return np.arange(int(SR * dur)) / SR


def noise(n):
    return rng.uniform(-1, 1, n)


def lp(x, k):
    """low-pass satu kutub (moving average) — cukup untuk bentuk halus."""
    if k <= 1:
        return x
    c = np.cumsum(np.insert(x, 0, 0.0))
    y = (c[k:] - c[:-k]) / k
    return np.concatenate([np.full(k - 1, y[0]), y])


def hp(x, k):
    return x - lp(x, k)


def fade(x, ms=15):
    n = min(int(SR * ms / 1000), len(x) // 2)
    if n < 1:
        return x
    w = np.linspace(0, 1, n)
    y = x.copy()
    y[:n] *= w
    y[-n:] *= w[::-1]
    return y


def norm(x, peak_db):
    p = np.max(np.abs(x)) or 1.0
    return x / p * (10 ** (peak_db / 20.0))


def save(code, name, x, status="dibuat", note=""):
    x = np.clip(x, -1, 1)
    pcm = (x * 32767).astype("<i2")
    p = os.path.join(OUT, name)
    ch = 1 if pcm.ndim == 1 else pcm.shape[1]
    with wave.open(p, "wb") as w:
        w.setnchannels(ch)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    MAN.append({"code": code, "file": os.path.relpath(p, ROOT).replace("\\", "/"), "bytes": os.path.getsize(p), "status": status, "note": note})
    print("%-4s %9d  %s" % (code, os.path.getsize(p), name))


# K01 ambient hujan — 30 dtk stereo, noise terlowpass + lapis desis
n = int(SR * 30)
def rain():
    base = lp(noise(n), 5) * 0.6 + lp(noise(n), 28) * 0.35
    lfo = 0.75 + 0.25 * np.sin(2 * np.pi * np.arange(n) / n * 3)
    return fade(lp(base, 3) * lfo, 400)
save("K01", "hh_audio_amb_hujan_v01.wav", norm(np.stack([rain(), rain()], axis=1), -8), status="sebagian",
     note="WAV stereo 30 dtk; OGG/Opus belum (ffmpeg tidak ada)")

# K02 ambient kota malam — 40 dtk, dengung rendah + sirine samar
TT = t(40)
hum = 0.5 * np.sin(2 * np.pi * 52 * TT) + 0.3 * np.sin(2 * np.pi * 78 * TT) + 0.2 * lp(noise(len(TT)), 60)
traffic = lp(noise(len(TT)), 140) * (0.55 + 0.2 * np.sin(2 * np.pi * TT / 9.0))
siren = np.zeros(len(TT))
i0, i1 = int(SR * 14), int(SR * 19)
tt = np.arange(i1 - i0) / SR
f = 600 + 120 * np.abs(np.sin(2 * np.pi * tt * 0.55))
siren[i0:i1] = 0.07 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.hanning(i1 - i0)
save("K02", "hh_audio_amb_kota_v01.wav", fade(norm(hum * 0.5 + traffic * 0.5 + siren, -9), 400), status="sebagian",
     note="WAV mono 40 dtk; sirine samar di detik 14–19; OGG belum")

# K03 dengung CRT — loop 5 dtk
TT = t(5)
crt = 0.5 * np.sin(2 * np.pi * 55 * TT) + 0.22 * np.sin(2 * np.pi * 110 * TT) + 0.10 * np.sin(2 * np.pi * 15750 / 8 * TT) + 0.12 * hp(noise(len(TT)), 3)
save("K03", "hh_audio_crt_hum_v01.wav", fade(norm(crt, -10), 20), note="loop 5 dtk (275 siklus 55 Hz = bulat), desis listrik tipis")

# K04 klik UI — 60 ms
TT = t(0.06)
k = (np.sin(2 * np.pi * 1450 * TT) * 0.7 + hp(noise(len(TT)), 2) * 0.5) * np.exp(-TT * 95)
save("K04", "hh_audio_ui_klik_v01.wav", norm(k, -3), note="60 ms, kering tanpa gema, puncak −3 dBFS")

# K05 hover — 35 ms
TT = t(0.035)
h = np.sin(2 * np.pi * 2350 * TT) * np.exp(-TT * 130)
save("K05", "hh_audio_ui_hover_v01.wav", norm(h, -9), note="35 ms, lebih tinggi & pelan dari K04")

# K06 chime discovery — dua nada naik
TT = t(0.6)
freq = np.where(TT < 0.22, 523.25, 783.99)
env = np.where(TT < 0.22, np.exp(-(TT % 0.22) * 11), np.exp(-(TT - 0.22) * 7))
ch = (np.sin(2 * np.pi * np.cumsum(freq) / SR) + 0.25 * np.sin(4 * np.pi * np.cumsum(freq) / SR)) * env
save("K06", "hh_audio_chime_discovery_v01.wav", fade(norm(ch, -4), 8), note="600 ms, C5 → G5, hangat (satu-satunya SFX yang enak didengar)")

# K07 balik halaman — 320 ms
TT = t(0.32)
pg = hp(noise(len(TT)), 2) * (np.sin(np.pi * TT / 0.32) ** 1.5) * (0.6 + 0.4 * np.sin(2 * np.pi * 26 * TT))
save("K07", "hh_audio_halaman_v01.wav", fade(norm(pg, -6), 8), note="320 ms, desis kertas (noise tersaring), bukan bunyi digital")

# K08 ketikan terminal — loop 1,5 dtk, 9 ketukan
def key_click():
    TT = t(0.03)
    return (np.sin(2 * np.pi * 185 * TT) * 0.6 + noise(len(TT)) * 0.5) * np.exp(-TT * 140)


ky = np.zeros(int(SR * 1.5))
for tx in np.linspace(0.06, 1.36, 9) + rng.uniform(-0.012, 0.012, 9):
    i = int(tx * SR)
    c = key_click() * rng.uniform(0.7, 1.0)
    ky[i:i + len(c)] += c[: max(0, len(ky) - i)]
save("K08", "hh_audio_terminal_ketik_v01.wav", fade(norm(ky, -6), 5), note="loop 1,5 dtk, 9 ketukan mekanik pelan")

# K09 pintu berderit — 1000 ms, nada turun
TT = t(1.0)
f = 240 * np.exp(-TT * 0.9) + 70 + 6 * np.sin(2 * np.pi * 9 * TT)
ph = 2 * np.pi * np.cumsum(f) / SR
cr = (np.sin(ph) + 0.4 * np.sin(2 * ph) + 0.2 * np.sin(3 * ph)) * (0.35 + 0.65 * np.abs(np.sin(2 * np.pi * 1.4 * TT))) * np.exp(-TT * 1.6)
cr += hp(noise(len(TT)), 2) * 0.08 * np.exp(-TT * 2)
save("K09", "hh_audio_pintu_derit_v01.wav", fade(norm(cr, -4), 15), note="1000 ms, logam tua satu nada turun, tanpa jumpscare")

# K10 BGM loop — 60 dtk, pad dingin + motif piano hangat
TT = t(60)
pad = (np.sin(2 * np.pi * 110 * TT) + 0.6 * np.sin(2 * np.pi * 164.81 * TT) + 0.45 * np.sin(2 * np.pi * 261.63 * TT) + 0.3 * np.sin(2 * np.pi * 196 * TT))
pad *= 0.18 * (0.8 + 0.2 * np.sin(2 * np.pi * TT / 15.0))
motif = np.zeros(len(TT))
for st, fr, du in ((4, 440.0, 2.4), (9, 523.25, 2.2), (14, 493.88, 3.0), (20, 440.0, 2.4), (26, 329.63, 3.0),
                   (33, 392.0, 2.2), (38, 440.0, 2.6), (44, 523.25, 2.4), (50, 659.25, 2.0), (54, 587.33, 3.0)):
    tt = t(du)
    n0 = len(tt)
    env = (1 - np.exp(-tt * 60)) * np.exp(-tt * 1.1)
    note = (np.sin(2 * np.pi * fr * tt) + 0.3 * np.sin(4 * np.pi * fr * tt) + 0.1 * np.sin(6 * np.pi * fr * tt)) * env * 0.5
    i = int(st * SR)
    motif[i:i + n0] += note[: max(0, len(motif) - i)]
bgm = norm(pad + motif, -9)
save("K10", "hh_audio_bgm_loop_v01.wav", fade(bgm, 600), status="sebagian", note="WAV mono 60 dtk (pad A2/E3/C4 + motif naik); OGG belum")

# K11 bunyi paket — 650 ms: lakban, kardus, denting logam
TT = t(0.65)
pk = np.zeros(len(TT))
i0, i1 = 0, int(SR * 0.25)
pk[i0:i1] += hp(noise(i1 - i0), 2) * np.hanning(i1 - i0) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 38 * np.arange(i1 - i0) / SR))) * 0.7
i2 = int(SR * 0.28)
tt2 = t(0.14)
pk[i2:i2 + len(tt2)] += (np.sin(2 * np.pi * 95 * tt2) * 0.9 + noise(len(tt2)) * 0.3) * np.exp(-tt2 * 26)
i3 = int(SR * 0.5)
tt3 = t(0.15)
pk[i3:i3 + len(tt3)] += (np.sin(2 * np.pi * 1760 * tt3) + 0.5 * np.sin(2 * np.pi * 2637 * tt3)) * np.exp(-tt3 * 22) * 0.35
save("K11", "hh_audio_paket_v01.wav", fade(norm(pk, -4), 8), note="650 ms: lakban (noise), kardus (thud 95 Hz), denting logam 1,76 kHz")

mp = os.path.join(ROOT, "public", "headhacker", "_manifest.json")
old = {}
if os.path.exists(mp):
    old = json.load(open(mp, encoding="utf-8"))
old.update({m["file"]: m for m in MAN})
json.dump(old, open(mp, "w", encoding="utf-8"), indent=1)
print("Audio selesai:", len(MAN), "berkas")
