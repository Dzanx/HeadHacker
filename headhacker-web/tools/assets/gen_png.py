"""HeadHacker — generator aset raster 2D (PNG/WebP/ICO) dengan PIL.

Jalankan:  python tools/assets/gen_png.py
Output:    public/headhacker/<kategori>/hh_<kategori>_<nama>_v01.<ext>
Font sementara: Arial Black (judul), Segoe UI (isi), Consolas (mono) — Archivo / Public Sans
dipakai di web lewat next/font; gambar ini dibuat sebagai aset jadi, jadi bentuk huruf bisa berbeda tipis.
"""
import json
import math
import os
import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PUB = os.path.join(ROOT, "public", "headhacker")
HH3D = r"C:\Users\Dzaha\OneDrive\Documents\HeadHacker-Assets\assets"
MALAM, BETON, KERTAS = "#121C22", "#2A363C", "#D9D3C3"
BIRU, SODIUM, REC, INK = "#6FA8C7", "#F2A33A", "#E4382C", "#0C1418"
FB = r"C:\Windows\Fonts"
F_JUDUL, F_ISI, F_ISIB, F_MONO = os.path.join(FB, "ariblk.ttf"), os.path.join(FB, "segoeui.ttf"), os.path.join(FB, "segoeuib.ttf"), os.path.join(FB, "consolab.ttf")
ARTS = ["#B9B3A5", "#8C8B80", "#465A63", "#161F25", "#55646B", "#345B70", "#B5A78E", "#1A2A33"]
MAN = []


def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def flt(p, kind="judul"):
    return ImageFont.truetype({"judul": F_JUDUL, "isi": F_ISI, "isib": F_ISIB, "mono": F_MONO}[kind], p)


def put(code, cat, name, img, status="dibuat", note="", quant=None):
    d = os.path.join(PUB, cat)
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, name)
    ext = name.rsplit(".", 1)[1].lower()
    if ext == "ico":
        img.save(p, sizes=[(16, 16), (32, 32)])
    elif ext == "webp":
        (img if img.mode == "RGBA" else img.convert("RGB")).save(p, quality=85, method=6)
    else:
        img.save(p, optimize=True)
    MAN.append({"code": code, "file": os.path.relpath(p, ROOT).replace("\\", "/"), "bytes": os.path.getsize(p), "status": status, "note": note})
    print("%-5s %8d  %s" % (code, os.path.getsize(p), os.path.relpath(p, ROOT)))


# ------------------------------------------------------------------ F02 favicon & app icons
def icon_img(size, bg=True, screws=False):
    S = 512
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0) if not bg else rgb(MALAM) + (255,))
    d = ImageDraw.Draw(im)
    if not bg:
        d.rounded_rectangle([16, 16, S - 16, S - 16], 128, fill=rgb(KERTAS))
        d.ellipse([176, 168, 336, 328], fill=rgb(INK))
        d.rectangle([238, 232, 278, 272], fill=rgb(BIRU))
    else:
        d.rounded_rectangle([24, 24, S - 24, S - 24], 120, fill=rgb(MALAM))
        d.rounded_rectangle([88, 88, S - 88, S - 88], 96, fill=rgb(KERTAS))
        d.ellipse([176, 168, 336, 328], fill=rgb(INK))
        d.rectangle([236, 230, 276, 270], fill=rgb(BIRU))
        if screws:
            d.ellipse([118, 118, 142, 142], fill=rgb(BETON))
    return im.resize((size, size), Image.LANCZOS)


put("F02", "brand", "favicon.ico", icon_img(32, bg=True, screws=False), note="32/16 px, turunan ikon F01")
put("F02", "brand", "icon-192.png", icon_img(192), note="manifest PWA")
put("F02", "brand", "icon-512.png", icon_img(512), note="manifest PWA")
put("F02", "brand", "apple-touch-icon.png", icon_img(180, bg=True, screws=True), note="180×180")

# ------------------------------------------------------------------ F03 OG 1200×630
og = Image.new("RGB", (1200, 630), rgb(MALAM))
d = ImageDraw.Draw(og)
d.text((96, 162), "SETIAP LANGKAH", font=flt(72), fill=rgb(KERTAS))
d.text((96, 250), "SELALU DIREKAM", font=flt(72), fill=rgb(KERTAS))
d.line([96, 356, 720, 356], fill=rgb(BIRU), width=4)
d.text((96, 384), "NVR-0741 // SILENT WATCH // 2045", font=flt(30, "mono"), fill=rgb(BIRU))
# elemen kanan: topeng dari ikon F01 dalam ukuran besar
mk = Image.new("RGBA", (330, 330), (0, 0, 0, 0))
dm = ImageDraw.Draw(mk)
dm.rounded_rectangle([6, 6, 324, 324], 92, fill=rgb(KERTAS))
dm.ellipse([84, 84, 246, 246], fill=rgb(INK))
dm.rectangle([148, 148, 186, 186], fill=rgb(BIRU))
dm.ellipse([40, 40, 60, 60], fill=rgb(BETON))
dm.rectangle([122, 272, 208, 284], fill=rgb(BETON))
mk2 = mk.resize((268, 268), Image.LANCZOS)
og.paste(mk2, (850, 180), mk2)
put("F03", "brand", "hh_brand_og_v01.png", og, note="1200×630, judul kiri + ikon kanan, teks di dalam 80% tengah")

# ------------------------------------------------------------------ G03 avatar operator 512 + glitch
av = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
d = ImageDraw.Draw(av)
d.ellipse([16, 16, 496, 496], fill=rgb(MALAM))
d.ellipse([16, 16, 496, 496], outline=rgb(BIRU), width=14)
d.ellipse([56, 56, 456, 456], fill=rgb("#161F25"))
for y in range(84, 440, 22):
    d.rectangle([70, y, 442, y + 8], fill=rgb("#345B70"))
d.rectangle([128, 250, 384, 262], fill=rgb(KERTAS))
d.ellipse([300, 110, 420, 230], fill=rgb(BIRU))
d.rectangle([300, 170, 420, 230], fill=rgb(MALAM))
put("G03", "chars", "hh_char_avatar_operator_v01.png", av, note="512×512 transparan, tanpa wajah, biru-monitor di atas malam-hujan")
for ch, dx in (("r", 8), ("b", -8)):
    r, g, b, a = av.split()
    blank = Image.new("L", av.size, 0)
    gl = Image.merge("RGBA", (r.transform(av.size, Image.AFFINE, (1, 0, -dx, 0, 1, 0), fill=0), g,
                               b.transform(av.size, Image.AFFINE, (1, 0, dx, 0, 1, 0), fill=0), a))
    put("G03", "chars", "hh_char_avatar_operator_%s_v01.png" % ch, gl, note="salinan geser kanal untuk glitch CSS")

# ------------------------------------------------------------------ E02 noise tile + overlay
random.seed(7)
nz = Image.new("RGBA", (256, 256))
px = nz.load()
for y in range(256):
    for x in range(256):
        v = random.randint(0, 255)
        px[x, y] = (v, v, v, 26)
put("E02", "screen", "hh_screen_noise_tile_v01.webp", nz, note="tile 256×256 grain RGBA, alpha 26 ≈ 0,10 (WebP agar ≤ 80 KB)")

ov = Image.new("RGBA", (1280, 720), (0, 0, 0, 0))
d = ImageDraw.Draw(ov)
d.text((40, 32), "NVR-0741 // CAM 03 // 03:14:07", font=flt(30, "mono"), fill=rgb(KERTAS))
d.rectangle([1092, 44, 1122, 74], fill=rgb(REC))
d.text((1134, 32), "REC", font=flt(30, "mono"), fill=rgb(REC))
d.text((1272, 664), "CAM 03", font=flt(28, "mono"), fill=rgb(KERTAS), anchor="ra")
put("E02", "screen", "hh_screen_overlay_v01.png", ov, note="1280×720 transparan: timecode kiri atas, REC kanan atas, nomor kamera kanan bawah")

# ------------------------------------------------------------------ J01 tekstur kertas 512 seamless
random.seed(11)
paper = Image.new("RGB", (512, 512), rgb(KERTAS))
pp = paper.load()
for y in range(512):
    row = random.randint(-3, 2)
    for x in range(512):
        n = random.randint(-4, 3) + row
        r, g, b = rgb(KERTAS)
        pp[x, y] = (max(0, min(255, r + n)), max(0, min(255, g + n)), max(0, min(255, b + n - 1)))
put("J01", "journal", "hh_journal_kertas_tile_v01.webp", paper, note="tile 512×512 seamless (noise acak rendah), overlay opacity 0,05–0,08 (WebP agar ≤ 80 KB)")

# ------------------------------------------------------------------ J06 Sector 7 tersensor
pg = Image.new("RGB", (1200, 1600), rgb(KERTAS))
pg.paste(paper.resize((1200, 1600)), (0, 0))
d = ImageDraw.Draw(pg)
d.text((96, 96), "SECTOR 7", font=flt(118), fill=rgb(INK))
d.text((100, 236), "ARSIP TERBATAS — NVR-0741 — SALINAN TIDAK RESMI", font=flt(26, "mono"), fill=rgb(BETON))
d.line([96, 290, 1104, 290], fill=rgb(INK), width=6)
random.seed(3)
y = 340
for i in range(18):
    ln = random.randint(520, 1000)
    d.rectangle([96, y, 96 + ln, y + 12], fill=rgb("#B8B2A2"))
    y += 40
y = 360
for i in range(9):
    w = random.randint(180, 620)
    x0 = random.randint(96, 1104 - w)
    d.rectangle([x0, y, x0 + w, y + 26], fill=rgb(INK))
    y += 80
d.text((96, 1420), "Halaman ini sengaja tidak memuat isi asli.", font=flt(26, "mono"), fill=rgb(BETON))
st = Image.new("RGBA", (420, 170), (0, 0, 0, 0))
ds = ImageDraw.Draw(st)
ds.rectangle([6, 6, 412, 162], outline=rgb(REC), width=8)
ds.text((210, 86), "CLASSIFIED", font=flt(58), fill=rgb(REC), anchor="mm")
st = st.rotate(9, expand=True, resample=Image.BICUBIC)
pg.paste(st, (560, 980), st)
em = Image.new("RGBA", (700, 700), (0, 0, 0, 0))
de = ImageDraw.Draw(em)
de.ellipse([70, 70, 630, 630], outline=rgb(BETON) + (90,), width=10)
de.ellipse([260, 260, 440, 440], outline=rgb(BETON) + (90,), width=10)
de.line([70, 350, 630, 350], fill=rgb(BETON) + (90,), width=8)
de.line([350, 70, 350, 630], fill=rgb(BETON) + (90,), width=8)
pg.paste(em, (250, 700), em)
put("J06", "journal", "hh_journal_sector7_v01.png", pg, note="1200×1600; sensor berupa bidang #0C1418, bukan blur; tidak ada isi asli di berkas")

# ------------------------------------------------------------------ L04 kartu registri NVR-0741
cd = Image.new("RGB", (1024, 648), rgb("#CFC9B9"))
d = ImageDraw.Draw(cd)
d.rectangle([0, 0, 1024, 96], fill=rgb(INK))
d.text((40, 24), "KARTU REGISTRI OPERATOR", font=flt(40), fill=rgb(KERTAS))
d.text((984, 26), "NVR-0741", font=flt(44, "mono"), fill=rgb(SODIUM), anchor="ra")
d.rectangle([40, 136, 344, 520], fill=rgb(BETON))
d.ellipse([146, 190, 238, 282], fill=rgb(INK))
d.rounded_rectangle([100, 292, 284, 520], 40, fill=rgb(INK))
d.polygon([(0, 0), (300, 0), (0, 190)], fill=rgb(BIRU)) if False else None
yz = 140
for lab, val in (("KODE", "NVR-0741"), ("TERBIT", "14 03 2045"), ("SEKTOR", "SECTOR 7 — AKSES DIBATASI"), ("STATUS", "AKTIF / DIPANTAU")):
    d.text((384, yz), lab, font=flt(22, "mono"), fill=rgb(BETON))
    d.text((384, yz + 28), val, font=flt(34, "isib"), fill=rgb(INK))
    yz += 92
d.rounded_rectangle([640, 470, 760, 590], 16, fill=rgb(SODIUM), outline=rgb(INK), width=4)
for i in range(3):
    d.line([640, 510 + i * 30, 760, 510 + i * 30], fill=rgb(INK), width=4)
    d.line([676 + i * 34, 470, 676 + i * 34, 590], fill=rgb(INK), width=4)
random.seed(5)
bx = 800
while bx < 984:
    w = random.choice([3, 5, 8, 11])
    d.rectangle([bx, 476, bx + w, 590], fill=rgb(INK))
    bx += w + random.choice([4, 6, 9])
for i in range(1, 7):
    d.line([384 + i * 86, 136, 384 + i * 86, 452], fill=rgb("#B8B2A2"), width=2)
put("L04", "world", "hh_world_kartu_registri_v01.png", cd, note="1024×648; barcode dekoratif (tidak memuat data); chip sodium; tanpa arti NVR-0741")

# ------------------------------------------------------------------ L02 poster satir
ps = Image.new("RGB", (1024, 1536), rgb(KERTAS))
d = ImageDraw.Draw(ps)
d.rectangle([0, 0, 1024, 470], fill=rgb(BETON))
d.text((64, 56), "INDONESIA", font=flt(128), fill=rgb(KERTAS))
d.text((64, 190), "EMAS", font=flt(190), fill=rgb(SODIUM))
d.text((64, 400), "2045 — SEMUA TERLIHAT, SEMUA TERATUR", font=flt(30, "mono"), fill=rgb(BIRU))
d.rectangle([0, 470, 1024, 1180], fill=rgb("#1A2A33"))
d.rectangle([560, 560, 800, 700], fill=rgb("#2A363C"))
for i in range(4):
    d.rectangle([580 + i * 54, 500, 606 + i * 54, 560], fill=rgb("#2A363C"))
for i in range(18):
    d.rectangle([560 + (i % 6) * 40, 590 + (i // 6) * 36, 588 + (i % 6) * 40, 610 + (i // 6) * 36], fill=rgb(SODIUM) if i % 5 == 0 else rgb("#0C1418"))
d.rectangle([64, 900, 1024, 1180], fill=rgb(MALAM))
for i in range(9):
    cx = 110 + i * 100
    d.ellipse([cx, 960, cx + 46, 1006], fill=rgb(INK))
    d.rounded_rectangle([cx - 10, 1006, cx + 56, 1180], 10, fill=rgb(INK))
d.rectangle([64, 900, 1024, 912], fill=rgb(BIRU))
d.line([920, 470, 920, 900], fill=rgb(INK), width=10)
d.rectangle([860, 520, 980, 580], fill=rgb(INK))
d.ellipse([900, 548, 940, 588], fill=rgb(REC))
d.text((64, 1240), "Kemajuan yang terukur.", font=flt(52), fill=rgb(INK))
d.text((64, 1310), "Demi keamanan bersama, setiap langkah dicatat.", font=flt(34, "isi"), fill=rgb(BETON))
d.text((64, 1440), "KOMITE ARSIP KOTA // EDISI FIKTIF UNTUK DUNIA GAME", font=flt(24, "mono"), fill=rgb(BETON))
put("L02", "world", "hh_world_poster_emas_v01.png", ps, note="1024×1536, poster fiktif datar; tanpa simbol/lembaga/pejabat nyata")

# ------------------------------------------------------------------ G02 tiga varian topeng 1024 RGBA
def mask_front(variant):
    im = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([60, 40, 964, 944], fill=rgb(KERTAS), outline=rgb(INK), width=16)
    d.pieslice([60, 40, 964, 944], 20, 110, fill=rgb("#B9B3A5"))
    d.ellipse([60, 40, 964, 944], outline=rgb(INK), width=16)
    d.ellipse([392, 300, 632, 540], fill=rgb(BETON), outline=rgb(INK), width=10)
    d.ellipse([422, 330, 602, 510], fill=rgb(INK))
    d.polygon([(458, 386), (492, 358), (508, 386), (474, 412)], fill=rgb(BIRU))
    for sx, sy in ((420, 318), (604, 318), (420, 522), (604, 522)):
        d.ellipse([sx - 14, sy - 14, sx + 14, sy + 14], fill=rgb(INK))
    d.rounded_rectangle([420, 730, 604, 790], 8, fill=rgb("#8C8B80"), outline=rgb(INK), width=8)
    if variant == "utuh":
        d.text((512, 760), "SN 0741", font=flt(34, "mono"), fill=rgb(INK), anchor="mm")
    elif variant == "kerok":
        random.seed(9)
        d.rectangle([432, 742, 592, 778], fill=rgb("#8C8B80"))
        for i in range(16):
            x0 = 430 + i * 10 + random.randint(-3, 3)
            d.line([x0, 734 + random.randint(-4, 6), x0 + random.randint(8, 30), 786 + random.randint(-6, 4)], fill=rgb(KERTAS), width=5)
        d.text((470, 760), "SN 0", font=flt(34, "mono"), fill=rgb(INK), anchor="mm")
    elif variant == "retak":
        d.text((512, 760), "SN 0741", font=flt(34, "mono"), fill=rgb(INK), anchor="mm")
        pts = [(120, 220), (200, 300), (176, 380), (250, 430), (236, 520), (300, 580)]
        d.line(pts, fill=rgb(INK), width=7)
        d.line([(200, 300), (270, 280)], fill=rgb(INK), width=7)
        d.line([(236, 520), (310, 520)], fill=rgb(INK), width=7)
    return im


for v in ("utuh", "kerok", "retak"):
    put("G02", "chars", "hh_char_topeng_%s_v01.png" % v, mask_front(v), note="1024×1024 transparan, posisi & pencahayaan identik antar varian")

# ------------------------------------------------------------------ G01 concept sheet 3000×2000
cs = Image.new("RGB", (3000, 2000), rgb(KERTAS))
d = ImageDraw.Draw(cs)
d.rectangle([0, 0, 3000, 110], fill=rgb(INK))
d.text((60, 28), "HEAD — CONCEPT SHEET // SHELL KERTAS-BERITA, LENSA HITAM, PELAT LOGAM", font=flt(44), fill=rgb(KERTAS))
for i, (lab, cx) in enumerate((("DEPAN", 520), ("SAMPING", 1500), ("BELAKANG", 2480))):
    d.line([cx, 240, cx, 1760], fill=rgb("#B8B2A2"), width=3)
    if lab == "DEPAN":
        mf = mask_front("utuh").resize((760, 760), Image.LANCZOS)
        cs.paste(mf, (cx - 380, 520), mf)
    elif lab == "SAMPING":
        d.ellipse([cx - 380, 520, cx + 380, 1280], fill=rgb(KERTAS), outline=rgb(INK), width=16)
        d.pieslice([cx - 380, 520, cx + 380, 1280], 150, 260, fill=rgb("#B9B3A5"))
        d.ellipse([cx - 380, 520, cx + 380, 1280], outline=rgb(INK), width=16)
        d.rounded_rectangle([cx + 330, 800, cx + 470, 1000], 26, fill=rgb(BETON), outline=rgb(INK), width=12)
        d.rounded_rectangle([cx + 470, 800, cx + 500, 1000], 8, fill=rgb(INK))
    else:
        d.ellipse([cx - 380, 520, cx + 380, 1280], fill=rgb(KERTAS), outline=rgb(INK), width=16)
        d.pieslice([cx - 380, 520, cx + 380, 1280], 30, 150, fill=rgb("#B9B3A5"))
        d.ellipse([cx - 380, 520, cx + 380, 1280], outline=rgb(INK), width=16)
        d.rounded_rectangle([cx - 110, 1150, cx + 110, 1220], 10, fill=rgb(BETON), outline=rgb(INK), width=10)
        d.text((cx, 1186), "SN 0741", font=flt(34, "mono"), fill=rgb(KERTAS), anchor="mm")
    d.text((cx, 1360), lab, font=flt(56, "mono"), fill=rgb(INK), anchor="mm")
for i in range(3):
    ex = 300 + i * 180
    d.ellipse([ex, 1520, ex + 130, 1650], fill=rgb(MALAM), outline=rgb(INK), width=8)
    d.ellipse([ex + 36, 1556, ex + 96, 1616], fill=rgb(KERTAS))
    if i == 1:
        d.line([ex + 20, 1560, ex + 110, 1612], fill=rgb(REC), width=6)
    if i == 2:
        d.ellipse([ex + 50, 1570, ex + 82, 1602], fill=rgb(REC))
d.text((300, 1700), "SKETSA EKSPRESI", font=flt(34, "mono"), fill=rgb(BETON))
put("G01", "chars", "hh_char_concept_head_v01.png", cs, note="3000×2000: depan/samping/belakang + 3 sketsa ekspresi; versi vektor belum")

# ------------------------------------------------------------------ L01 skyline 2560×1080 (3 lapisan + komposit)
random.seed(21)
W, H = 2560, 1080
sky = Image.new("RGBA", (W, H), (0, 0, 0, 0))
far = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(far)
x = 0
while x < W:
    w = random.randint(50, 130)
    h = random.randint(260, 520)
    d.rectangle([x, H - h, x + w, H], fill=rgb("#1B2A33") + (255,))
    x += w + random.randint(-8, 14)
mid = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(mid)
x = 980
while x < W:
    w = random.randint(70, 150)
    h = random.randint(420, 760)
    d.rectangle([x, H - h, x + w, H], fill=rgb("#2A363C") + (255,))
    for yy in range(H - h + 22, H - 40, 34):
        for xx in range(x + 12, x + w - 12, 22):
            if random.random() < 0.72:
                d.rectangle([xx, yy, xx + 9, yy + 14], fill=(rgb(BIRU) if random.random() < 0.8 else rgb(KERTAS)) + (255,))
    x += w + random.randint(4, 22)
near = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(near)
x = 0
while x < 1060:
    w = random.randint(110, 210)
    h = random.randint(240, 470)
    d.rectangle([x, H - h, x + w, H], fill=rgb(MALAM) + (255,))
    if random.random() < 0.5:
        d.rectangle([x + 20, H - h - 50, x + 70, H - h], fill=rgb("#0C1418") + (255,))
    if random.random() < 0.7:
        d.rectangle([x + w - 44, H - h + 70, x + w - 14, H - h + 100], fill=rgb(SODIUM) + (255,))
    x += w + random.randint(-10, 10)
d.line([(0, 300), (420, 360), (900, 330), (1060, 400)], fill=rgb("#0C1418") + (255,), width=5)
comp = Image.new("RGBA", (W, H), rgb(MALAM) + (255,))
comp.alpha_composite(far)
comp.alpha_composite(mid)
comp.alpha_composite(near)
put("L01", "world", "hh_world_skyline_l01_v01.webp", comp, note="2560×1080 komposit; 3 lapisan terpisah (jauh/sedang/dekat) tersedia sebagai PNG transparan")
for nm, lay in (("jauh", far), ("sedang", mid), ("dekat", near)):
    put("L01", "world", "hh_world_skyline_lapisan_%s_v01.png" % nm, lay, note="lapisan transparan 2560×1080")

# ------------------------------------------------------------------ M01–M06 toko (1200×1200 / 1200×1600)
def shop_bg(sz, col=MALAM):
    return Image.new("RGB", sz, rgb(col))


tee = shop_bg((1200, 1200))
d = ImageDraw.Draw(tee)
body = [(330, 190), (450, 130), (750, 130), (870, 190), (1010, 330), (920, 420), (840, 360), (840, 1050), (360, 1050), (360, 360), (280, 420), (190, 330)]
d.polygon(body, fill=rgb(BETON), outline=rgb(INK))
d.line(body + [body[0]], fill=rgb(INK), width=10)
d.arc([450, 130, 750, 260], 0, 180, fill=rgb(INK), width=12)
d.text((420, 460), "HEAD", font=flt(60), fill=rgb(KERTAS))
d.text((420, 524), "HACKER", font=flt(60), fill=rgb(KERTAS))
put("M01", "shop", "hh_shop_kaos_v01.webp", tee, note="1200×1200; kaos beton-basah, wordmark dada kiri, tanpa model")

pm = shop_bg((1200, 1200), BETON)
d = ImageDraw.Draw(pm)
d.rectangle([300, 170, 900, 1010], fill=rgb("#1A2A33"))
poster = ps.resize((560, 840), Image.LANCZOS)
pm.paste(poster, (320, 190))
d.rectangle([320, 190, 880, 1030], outline=rgb(INK), width=10)
d.ellipse([586, 150, 614, 178], fill=rgb(SODIUM), outline=rgb(INK), width=4)
put("M02", "shop", "hh_shop_poster_v01.webp", pm, note="1200×1200; poster L02 di dinding beton-basah, satu pin")

stk = shop_bg((1200, 1200), KERTAS)
d = ImageDraw.Draw(stk)
cells = [(90, 90, 560, 560), (640, 90, 1110, 560), (90, 640, 560, 1110), (640, 640, 1110, 1110)]
for i, (x0, y0, x1, y1) in enumerate(cells):
    for xx in range(x0, x1, 26):
        d.line([xx, y0, xx + 13, y0], fill=rgb(BETON), width=4)
        d.line([xx, y1, xx + 13, y1], fill=rgb(BETON), width=4)
    for yy in range(y0, y1, 26):
        d.line([x0, yy, x0, yy + 13], fill=rgb(BETON), width=4)
        d.line([x1, yy, x1, yy + 13], fill=rgb(BETON), width=4)
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    if i == 0:
        d.ellipse([cx - 150, cy - 150, cx + 150, cy + 150], outline=rgb(INK), width=16)
        d.ellipse([cx - 50, cy - 50, cx + 50, cy + 50], outline=rgb(INK), width=14)
    elif i == 1:
        d.rounded_rectangle([cx - 150, cy - 160, cx + 150, cy + 160], 50, fill=rgb(KERTAS), outline=rgb(INK), width=12)
        d.ellipse([cx - 80, cy - 90, cx + 80, cy + 70], fill=rgb(INK))
        d.rectangle([cx - 20, cy - 40, cx + 20, cy], fill=rgb(BIRU))
    elif i == 2:
        d.text((cx, cy - 30), "HEADHACKER", font=flt(62), fill=rgb(INK), anchor="mm")
    else:
        for k, line in enumerate(("Every shortcut", "has a price.")):
            d.text((cx, cy - 40 + k * 62), line, font=flt(54, "isib"), fill=rgb(INK), anchor="mm")
put("M03", "shop", "hh_shop_stiker_v01.webp", stk, note="1200×1200; 4 potongan stiker di atas kertas-berita dengan garis potong putus-putus")

def fit_into(src, size):
    return ImageOps.fit(src, size, Image.LANCZOS)

quad = shop_bg((1200, 1200), MALAM)
srcs = [os.path.join(PUB, "world", "hh_world_skyline_l01_v01.webp"),
        os.path.join(HH3D, "A07_diorama_gang", "preview", "toon_web.png"),
        os.path.join(HH3D, "B01_pintu_hideout", "preview", "toon_web.png"),
        os.path.join(HH3D, "A01_crt_cembung", "preview", "toon_web.png")]
for i, s in enumerate(srcs):
    if os.path.exists(s):
        im = fit_into(Image.open(s).convert("RGB"), (588, 588))
        quad.paste(im, (6 + (i % 2) * 600, 6 + (i // 2) * 600))
put("M04", "shop", "hh_shop_wallpaper_pack_v01.webp", quad, note="1200×1200; kisi 2×2 dari L01, A07, B01, A01 (label ditulis UI)")

ap = shop_bg((1200, 1200), "#B5A78E")
sheets = [(Image.open(os.path.join(PUB, "chars", "hh_char_concept_head_v01.png")).convert("RGB").resize((900, 600)),
           Image.open(os.path.join(PUB, "world", "hh_world_poster_emas_v01.png")).convert("RGB").resize((420, 630)),
           Image.open(os.path.join(PUB, "chars", "hh_char_topeng_utuh_v01.png")).convert("RGB").resize((520, 520)))]
for im, xy, ang, fillc in ((sheets[0][0], (110, 160), 2, KERTAS), (sheets[0][1], (700, 420), -6, KERTAS), (sheets[0][2], (240, 560), -5, KERTAS)):
    r = im.rotate(ang, expand=True, resample=Image.BICUBIC, fillcolor=rgb(fillc))
    ap.paste(r, xy)
put("M05", "shop", "hh_shop_art_pack_v01.webp", ap, note="1200×1200; tumpukan concept sheet, poster, topeng di atas meja kardus")

se = shop_bg((1200, 1600), MALAM)
d = ImageDraw.Draw(se)
mf = mask_front("utuh").resize((760, 760), Image.LANCZOS)
se.paste(mf, (430, 420), mf)
d.rectangle([0, 1180, 1200, 1210], fill=rgb(SODIUM))
d.ellipse([150, 1320, 330, 1500], fill=rgb(SODIUM), outline=rgb(INK), width=10)
d.ellipse([204, 1374, 276, 1446], fill=rgb(INK))
d.rectangle([560, 1340, 1100, 1352], fill=rgb("#465A63"))
put("M06", "shop", "hh_shop_special_edition_v01.webp", se, note="1200×1600; topeng kanan, ruang judul kiri, pita + segel sodium (satu-satunya produk hangat dominan)")

# ------------------------------------------------------------------ E01 dua view dari render 3D (sebagian)
for nm, sub, note in (("gang", "A07_diorama_gang", "view gang dari diorama A07 (render three.js 1920×1080, dipotong 16:9 1280×720)"),
                      ("hideout", "B01_pintu_hideout", "view depan Hideout dari pintu B01 (render three.js 1920×1080, 1280×720)")):
    s = os.path.join(HH3D, sub, "preview", "toon_web.png")
    if os.path.exists(s):
        im = ImageOps.fit(Image.open(s).convert("RGB"), (1280, 720), Image.LANCZOS)
        put("E01", "screen", "hh_screen_cctv_%s_v01.webp" % nm, im, status="sebagian", note=note)

# ------------------------------------------------------------------ manifest
mp = os.path.join(PUB, "_manifest.json")
old = {}
if os.path.exists(mp):
    old = json.load(open(mp, encoding="utf-8"))
old.update({m["file"]: m for m in MAN})
json.dump(old, open(mp, "w", encoding="utf-8"), indent=1)
print("PNG/WebP selesai:", len(MAN), "berkas")
