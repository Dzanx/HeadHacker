"""HeadHacker — menyusun docs/ASET-HEADHACKER.md dari public/headhacker/_manifest.json.

Jalankan setelah gen_svg.py, gen_png.py, gen_audio.py:
    python tools/assets/gen_doc.py
Entri manifest yang berkasnya sudah tidak ada dibuang otomatis.
"""
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PUB = os.path.join(ROOT, "public", "headhacker")
MANP = os.path.join(PUB, "_manifest.json")
DOC = os.path.join(ROOT, "docs", "ASET-HEADHACKER.md")

man = json.load(open(MANP, encoding="utf-8"))
man = {k: v for k, v in man.items() if os.path.exists(os.path.join(ROOT, v["file"]))}
json.dump(man, open(MANP, "w", encoding="utf-8"), indent=1)

CATS = [
    ("E", "Intro & efek layar", "public/headhacker/screen/"),
    ("F", "Branding", "public/headhacker/brand/"),
    ("G", "Karakter 2D", "public/headhacker/chars/"),
    ("T", "Kustomisasi topeng", "public/headhacker/mask/"),
    ("J", "Journal & dokumen", "public/headhacker/journal/"),
    ("U", "Ikon & HUD", "public/headhacker/icons/"),
    ("K", "Audio", "public/headhacker/audio/"),
    ("L", "Latar dunia 2045", "public/headhacker/world/"),
    ("M", "Toko", "public/headhacker/shop/"),
    ("N", "Galeri & proses", "public/headhacker/gallery/"),
]
BUDGET = {  # anggaran dari ASET-2D-AUDIO.md (byte), None = tidak ditetapkan
    "U": 4096, "G04": 4096, "F01": 8192, "J03": 8192, "J05": 8192,
    "F02": 300000, "F03": 300000, "E01": 180000, "E02": 300000,
    "J01": 80000, "J02": 300000, "J04": 300000,
    "K01": 1200000, "K02": 1000000, "K03": 200000, "K04": 30000, "K05": 20000, "K06": 80000, "K07": 80000,
    "K08": 60000, "K09": 150000, "K10": 1500000, "K11": 100000,
    "L01": 400000, "L02": 400000, "L04": 300000, "M01": 150000, "M": 300000, "G": 600000, "N": 300000,
}
NAMA = {
    "E01": "Tampilan CCTV 4 view", "E02": "Overlay noise + timestamp", "E03": "Efek glitch & transisi",
    "E04": "Font monospace CMD", "E05": "Sosok meletakkan paket", "E06": "Naskah boot CMD",
    "F01": "Logo & wordmark HEADHACKER", "F02": "Favicon", "F03": "Gambar OG 1200×630", "F04": "Layar loading",
    "G01": "Concept sheet Head", "G02": "Varian topeng (3)", "G03": "Avatar Operator", "G04": "Emblem Silent Watch",
    "G05": "Potret Killya", "T01": "Lensa (3 varian)", "T02": "Antena (2 varian)", "T03": "Pita warna (3 varian)",
    "T04": "Sistem slot & jangkar", "J01": "Tekstur kertas", "J02": "Sampul kulit", "J03": "Stempel CLASSIFIED / REDACTED",
    "J04": "Foto polaroid (3)", "J05": "Sticky note", "J06": "Halaman Sector 7 tersensor",
    "U01": "Ikon terkunci", "U02": "Ikon terbuka", "U03": "Ikon ✓ ditemukan", "U04": "Ikon mute / unmute",
    "U05": "Cincin hotspot", "U06": "Ikon lewati intro",
    "K01": "Ambient hujan", "K02": "Ambient kota malam", "K03": "Dengung CRT", "K04": "Klik UI", "K05": "Hover UI",
    "K06": "Chime discovery", "K07": "Balik halaman", "K08": "Ketikan terminal", "K09": "Pintu berderit",
    "K10": "BGM loop", "K11": "Bunyi paket",
    "L01": "Skyline kota — kontras kaya & miskin", "L02": "Poster satir Indonesia Emas", "L03": "Ticker berita",
    "L04": "Kartu registri NVR-0741", "L05": "Kliping berita koran",
    "M01": "Mockup kaos", "M02": "Mockup poster", "M03": "Mockup stiker", "M04": "Thumbnail wallpaper pack",
    "M05": "Thumbnail art pack", "M06": "Sampul Special Edition",
    "N01": "Screenshot gameplay", "N02": "Concept art", "N03": "Sketsa & render WIP", "N04": "Video teaser",
}
# aset yang memang belum bisa dibuat generator (butuh art/engine/ffmpeg) + alasan
BELUM = {
    "E01": "2 view lagi (lobi, koridor) butuh render adegan 3D yang belum ada; 2 view (gang, Hideout) diambil dari render A07 & B01",
    "E03": "komponen CSS/shader (clip-path + offset), bukan berkas gambar",
    "E04": "font dipasang lewat next/font (pilih JetBrains Mono / IBM Plex Mono / Space Mono), catat di tabel lisensi",
    "E05": "butuh keyframe siluet / video — bisa memakai model 3D B07",
    "E06": "naskah boot: disimpan sebagai data di kode, belum dibuat berkasnya",
    "F04": "komponen React (useProgress), bukan gambar",
    "G05": "potret art manual; menyentuh lore yang belum diputuskan",
    "T04": "spesifikasi slot: lihat catatan di bawah",
    "J02": "sampul kulit butuh art manual (belum)",
    "J04": "3 foto polaroid butuh art manual (belum)",
    "K01": "baru WAV (ffmpeg tidak terpasang → OGG/Opus belum)",
    "K02": "baru WAV → OGG belum",
    "K10": "baru WAV → OGG belum",
    "L03": "komponen ticker (data headline ada di kode, belum ditulis)",
    "L05": "kliping koran butuh art manual (belum)",
    "N01": "butuh screenshot dari build game Unity",
    "N02": "concept art tambahan (belum)",
    "N03": "tangkapan WIP dari Blender (belum)",
    "N04": "video teaser butuh render + ffmpeg",
}
LUAR = [  # semua kode di ASET-2D-AUDIO.md yang tidak masuk manifest
    ("P01–P07", "Model FBX untuk Unity", "di luar cakupan web (dokumen konteks)"),
]

rows_by_code = {}
for v in man.values():
    rows_by_code.setdefault(v["code"], []).append(v)


def budget_bytes(code):
    if code in BUDGET:
        return BUDGET[code]
    return BUDGET.get(code[0])


def fmt(n):
    return "%.0f KB" % (n / 1024.0) if n >= 1024 else "%d B" % n


out = []
A = out.append
A("# Dokumen Aset HeadHacker")
A("")
A("> Induk: `docs/ASET-2D-AUDIO.md` (spesifikasi E/F/G/T/J/U/K/L/M/N/P) dan `HEADHACKER_WEB_CONTEXT.md` bagian 8 (3D: A/B/C/D).")
A("> Berkas 2D & audio ada di `public/headhacker/<kategori>/`; berkas 3D ada di `HeadHacker-Assets/assets/` (di luar repo).")
A("> Tabel di dokumen ini **dihasilkan otomatis** dari `public/headhacker/_manifest.json` oleh `tools/assets/gen_doc.py`.")
A("> Generator: `tools/assets/gen_svg.py`, `gen_png.py`, `gen_audio.py`.")
A("")
A("## Legenda")
A("")
A("| Tanda | Arti |")
A("|---|---|")
A("| ✅ | Dibuat oleh generator: berkas ada, dalam anggaran, mengikuti palet & arah visual |")
A("| 🟡 | Sebagian: versi awal ada, spesifikasi belum lengkap (mis. masih WAV, 2 dari 4 view) |")
A("| ⬜ | Belum: butuh art manual / render engine / ffmpeg |")
A("")
tot_ok = sum(1 for v in man.values() if v["status"] == "dibuat")
tot_part = sum(1 for v in man.values() if v["status"] == "sebagian")
A("## Ringkasan")
A("")
A("| Kategori | Folder | Berkas jadi | Sebagian | Catatan |")
A("|---|---|---|---|---|")
for pre, label, folder in CATS:
    fs = [v for v in man.values() if v["code"].startswith(pre)]
    ok = sum(1 for v in fs if v["status"] == "dibuat")
    pa = sum(1 for v in fs if v["status"] == "sebagian")
    A("| %s — %s | `%s` | %d | %d | %s |" % (pre, label, folder, ok, pa, "selesai" if (ok + pa) and pa == 0 else ("sebagian" if ok + pa else "belum ada")))
A("| 3D — A/B/C/D (P0) | `HeadHacker-Assets/assets/` | 9 aset | — | lihat bagian 3D di bawah |")
A("| P01–P07 FBX Unity | — | — | — | di luar cakupan web |")
A("")
A("Total berkas 2D/audio di manifest: **%d** (%d dibuat, %d sebagian)." % (len(man), tot_ok, tot_part))
A("")
A("## Palet & aturan yang dipakai generator")
A("")
A("| Hal | Nilai |")
A("|---|---|")
A("| Token | `#121C22` malam-hujan · `#2A363C` beton-basah · `#D9D3C3` kertas-berita · `#6FA8C7` biru-monitor · `#F2A33A` lampu-sodium · `#E4382C` rec · tinta `#0C1418` |")
A("| Turunan yang dipakai | `#B9B3A5` / `#8C8B80` (kertas kusam & pita tengah) · `#465A63` (beton lebih muda) · `#1A2A33` (genangan/bayangan) · `#B5A78E` (kardus) · `#345B70` / `#55646B` (layar redup/mati) — semuanya turunan token, bukan aksen baru |")
A("| rec | hanya titik REC, lensa inframerah, cincin kamera di poster, stempel Sector 7 |")
A("| lampu-sodium | maksimal satu elemen per gambar (lampu poster, pin poster, segel Special Edition, LED) |")
A("| Nama berkas | `hh_<kategori>_<nama>_v01.<ext>` (ikon UI: `hh_ui_<nama>_v01.svg`; brand: `hh_brand_…`; app icon: nama standar PWA) |")
A("| Font di gambar | **sementara** Arial Black / Segoe UI / Consolas (pengganti Archivo / Public Sans / monospace) karena font web dimuat lewat `next/font`; lisensi tercatat di tabel bawah |")
A("")

# ---------------- 3D ringkas
A("## 3D — aset game (Unity) & web (R3F) — sudah dibuat sebelumnya")
A("")
A("| Kode | Berkas | Tris (anggaran) | Ukuran | Draw call web | Status |")
A("|---|---|---|---|---|---|")
T3 = [
    ("A01", "hh_a01_crt_cembung_v01.glb", "1.728 (≤8k)", "77 KB", "4"),
    ("A02", "hh_a02_monitor_modular_v01.glb", "88 (≤1,5k/unit)", "12 KB", "4"),
    ("A03", "hh_a03_kamera_cctv_v01.glb", "1.134 (≤6k)", "56 KB", "7"),
    ("A07", "hh_a07_diorama_gang_v01.glb", "660 (≤25k)", "42 KB", "15"),
    ("B01", "hh_b01_pintu_hideout_v01.glb", "84 (≤6k)", "11 KB", "5"),
    ("B04", "hh_b04_paket_v01.glb", "48 (≤2k)", "9 KB", "6"),
    ("B05", "hh_b05_topeng_v01.glb", "2.862 (≤12k)", "119 KB", "8"),
    ("B06", "hh_b06_perangkat_buku_v01.glb", "48 (≤4k)", "10 KB", "7"),
    ("B07", "hh_b07_siluet_v01.glb", "2.380 (≤3k)", "98 KB", "2"),
]
for c, f, tr, sz, dc in T3:
    A("| %s | `HeadHacker-Assets/assets/<folder>/%s` | %s | %s | %s | ✅ GLB + uji scene three.js; preset web `00-pipeline/web/hhPresets.js`, Unity `00-pipeline/unity/Shaders` + `Scripts` (belum dikompilasi di Unity) |" % (c, f, tr, sz, dc))
A("")
A("Detail per aset 3D (bagian, material, atlas, pivot) belum ditulis ke `reports/` — masih utang dari sesi sebelumnya.")
A("")

# ---------------- per kategori
for pre, label, folder in CATS:
    A("## %s — %s" % (pre, label))
    A("")
    codes = sorted({v["code"] for v in man.values() if v["code"].startswith(pre)})
    allcodes = sorted(k for k in NAMA if k.startswith(pre))
    if not allcodes:
        allcodes = codes
    A("| Kode | Aset | Status | Berkas | Ukuran | Anggaran | Catatan |")
    A("|---|---|---|---|---|---|---|")
    for c in allcodes:
        nm = NAMA.get(c, "")
        fs = rows_by_code.get(c, [])
        st = BELUM.get(c, "")
        if not fs:
            A("| %s | %s | ⬜ | — | — | — | %s |" % (c, nm, st or "belum dibuat"))
            continue
        worst = "sebagian" if any(v["status"] == "sebagian" for v in fs) else "dibuat"
        mark = "🟡" if worst == "sebagian" else "✅"
        bud = budget_bytes(c)
        for i, v in enumerate(fs):
            lim = fmt(bud) if bud else "—"
            over = " **di atas anggaran**" if bud and v["bytes"] > bud else ""
            note = v["note"] + ("; " + st if st else "")
            A("| %s | %s | %s | `%s` | %s%s | %s | %s |" % (c if i == 0 else "", nm if i == 0 else "", mark if i == 0 else "", v["file"].replace("public/headhacker/", ""), fmt(v["bytes"]), over, lim, note))
    A("")

A("## Catatan keputusan (menyimpang dari spesifikasi, disengaja)")
A("")
A("- **T04 / T01–T03:** part topeng memakai satu kanvas `viewBox=\"0 0 1024 1024\"` dengan jangkar yang sama seperti contoh T04 (`lens {512,400}`, `antenna {690,250}`, `band {512,310}`), bukan 512×512 terpisah — supaya bisa ditumpuk tanpa perhitungan posisi. Ditulis di `config/mask.js` saat fitur kustomisasi dikerjakan.")
A("- **T01 retak:** garis retak memakai `kertas-berita`, bukan `#0C1418`, karena tinta di atas kaca `#0C1418` tidak terbaca.")
A("- **J01 & E02 noise:** disimpan WebP (bukan PNG) supaya tile ≤ 80 KB.")
A("- **K01/K02/K10:** masih WAV karena `ffmpeg` tidak terpasang di mesin build (OGG/Opus belum bisa dibuat). WAV jauh di atas anggaran OGG — konversi diperlukan sebelum rilis.")
A("- **G01/G02/L02/M0x:** dibuat dengan menggambar bentuk datar (PIL), jadi garis & proporsi adalah aproksimasi dari model 3D B05 — bukan concept art tangan.")
A("")
A("## Tabel lisensi (diisi saat aset pihak ketiga dipakai)")
A("")
A("| Aset | Jenis | Sumber / pembuat | Lisensi | Atribusi wajib? | Dipakai di |")
A("|---|---|---|---|---|---|")
A("| E04 font monospace | Font | belum dipilih (kandidat: JetBrains Mono / IBM Plex Mono / Space Mono) | SIL OFL 1.1 | sertakan file lisensi | terminal, boot CMD |")
A("| Ikon UI U01–U06 | Ikon | digambar sendiri (bentuk geometris, tanpa library) | milik proyek | tidak | U01–U06 |")
A("| K01–K11 | Audio | disintesis sendiri (`gen_audio.py`, numpy) | milik proyek | tidak | ambient, SFX, BGM |")
A("| Font gambar 2D | Font | Arial Black, Segoe UI, Consolas (font sistem Windows, hanya untuk raster) | font sistem — jangan didistribusikan ulang | — | gambar 2D statis |")
A("| Archivo, Public Sans | Font | Google Fonts | SIL OFL 1.1 | sertakan file lisensi | seluruh situs (lewat next/font) |")
A("")
A("## Ceklis pengerjaan")
A("")
for pre, label, folder in CATS:
    allcodes = sorted(k for k in NAMA if k.startswith(pre))
    done = [c for c in allcodes if rows_by_code.get(c) and all(v["status"] == "dibuat" for v in rows_by_code[c])]
    part = [c for c in allcodes if rows_by_code.get(c) and any(v["status"] == "sebagian" for v in rows_by_code[c])]
    if not allcodes:
        continue
    A("- [%s] **%s** — selesai: %s%s" % ("x" if len(done) == len(allcodes) else " ", label, ", ".join(done) or "—",
                                        ("; sebagian: " + ", ".join(part)) if part else ""))
A("")
open(DOC, "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("doc:", DOC, len(out), "baris; manifest", len(man), "berkas")
for v in sorted(man.values(), key=lambda x: (x["code"], x["file"])):
    print("  %-4s %-9s %9d %s" % (v["code"], v["status"], v["bytes"], v["file"]))
