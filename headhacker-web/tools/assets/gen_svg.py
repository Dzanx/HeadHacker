"""HeadHacker — generator aset SVG (ikon UI, logo, emblem, stempel, part topeng, sticky note).

Jalankan:  python tools/assets/gen_svg.py
Output:    public/headhacker/<kategori>/hh_<kategori>_<nama>_v01.svg
Manifest:  public/headhacker/_manifest.json  (digabung, dipakai gen_doc.py)
Palet:     #121C22 malam-hujan, #2A363C beton-basah, #D9D3C3 kertas-berita,
           #6FA8C7 biru-monitor, #F2A33A lampu-sodium, #E4382C rec, #0C1418 tinta
Font:      Archivo (di sini fallback 'Arial Black' karena Archivo belum terpasang di mesin build;
           wordmark F01 wajib di-outline sebelum rilis produksi)
"""
import json
import math
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PUB = os.path.join(ROOT, "public", "headhacker")
INK = "#0C1418"
MALAM = "#121C22"
BETON = "#2A363C"
KERTAS = "#D9D3C3"
BIRU = "#6FA8C7"
SODIUM = "#F2A33A"
REC = "#E4382C"
FONT = "Archivo, 'Arial Black', sans-serif"

MAN = []


def put(cat, code, name, svg, status="dibuat", note=""):
    d = os.path.join(PUB, "svg", cat) if False else os.path.join(PUB, cat)
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, name)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(svg.strip() + "\n")
    MAN.append({"code": code, "file": os.path.relpath(p, ROOT).replace("\\", "/"), "bytes": os.path.getsize(p), "status": status, "note": note})
    print("%-5s %7d  %s" % (code, os.path.getsize(p), os.path.relpath(p, ROOT)))


def svg(vb, body, title=""):
    t = "<title>%s</title>" % title if title else ""
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="%s" fill="none">%s%s</svg>' % (vb, t, body))


# ---------------------------------------------------------------- F01 logo
def mask_icon(bg=False):
    fill_bg = MALAM if bg else "none"
    face = KERTAS
    return (
        '<rect x="2" y="2" width="60" height="60" rx="16" fill="%s"/>'
        '<rect x="6" y="6" width="52" height="52" rx="13" fill="%s"/>'
        '<circle cx="32" cy="31" r="14" fill="%s"/>'
        '<rect x="23.5" y="23.5" width="7" height="7" fill="%s"/>'
        '<circle cx="14.5" cy="15.5" r="2.4" fill="%s"/>'
        '<rect x="23" y="52" width="18" height="3" fill="%s"/>'
    ) % (fill_bg, face, INK, BIRU, BETON, BETON)


put("brand", "F01", "hh_brand_icon_v01.svg",
    svg("0 0 64 64", mask_icon(False), "HeadHacker — ikon"),
    note="ikon saja 64×64, satu warna kertas-berita + aksen biru-monitor")

put("brand", "F01", "hh_brand_icon_gelap_v01.svg",
    svg("0 0 64 64",
        '<rect x="2" y="2" width="60" height="60" rx="16" fill="%s"/>'
        '<circle cx="32" cy="31" r="14" fill="%s"/>'
        '<rect x="23.5" y="23.5" width="7" height="7" fill="%s"/>'
        '<circle cx="14.5" cy="15.5" r="2.4" fill="%s"/>'
        '<rect x="23" y="52" width="18" height="3" fill="%s"/>' % (MALAM, KERTAS, BIRU, KERTAS, KERTAS),
        "HeadHacker — ikon latar terang"),
    note="varian untuk latar kertas-berita")

put("brand", "F01", "hh_brand_logo_v01.svg",
    svg("0 0 520 96",
        '<g transform="translate(4 16)">%s</g>'
        '<text x="88" y="68" font-family="%s" font-weight="800" font-size="52" letter-spacing="2.5" fill="%s">HEADHACKER</text>'
        % (mask_icon(False), FONT, KERTAS),
        "HeadHacker — lockup horizontal"),
    note="lockup horizontal 520×96; <text> pakai Archivo — outline sebelum produksi")

put("brand", "F01", "hh_brand_logo_gelap_v01.svg",
    svg("0 0 520 96",
        '<circle cx="36" cy="47" r="30" fill="%s"/>'
        '<circle cx="36" cy="47" r="14" fill="%s"/>'
        '<rect x="27.5" y="39.5" width="7" height="7" fill="%s"/>'
        '<text x="88" y="68" font-family="%s" font-weight="800" font-size="52" letter-spacing="2.5" fill="%s">HEADHACKER</text>'
        % (MALAM, KERTAS, BIRU, FONT, MALAM),
        "HeadHacker — lockup latar terang"),
    note="lockup untuk latar kertas-berita")

# ---------------------------------------------------------------- G04 emblem
def emblem():
    pts = []
    for i in range(6):
        a0 = math.radians(i * 60)
        a1 = math.radians(i * 60 + 55)
        a2 = math.radians(i * 60 + 30)
        p0 = (32 + 27 * math.cos(a0), 32 + 27 * math.sin(a0))
        p1 = (32 + 27 * math.cos(a1), 32 + 27 * math.sin(a1))
        p2 = (32 + 10 * math.cos(a2), 32 + 10 * math.sin(a2))
        pts.append('<path d="M%.1f %.1f L%.1f %.1f L%.1f %.1f Z"/>' % (p0 + p1 + p2))
    return ('<g stroke="currentColor" stroke-width="2.4" stroke-linejoin="round">'
            '<circle cx="32" cy="32" r="28.5"/><circle cx="32" cy="32" r="9.5"/>%s</g>' % "".join(pts))


put("chars", "G04", "hh_char_emblem_silentwatch_v01.svg",
    svg("0 0 64 64", emblem(), "Silent Watch — emblem"), note="iris diafragma 6 bilah, monokrom currentColor, 64×64")

# ---------------------------------------------------------------- U01–U06 ikon
G = '<g stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'

put("icons", "U01", "hh_ui_lock_v01.svg",
    svg("0 0 24 24",
        '<title>Terkunci</title>' + G +
        '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>'
        '<circle cx="12" cy="16" r="1.2" fill="currentColor" stroke="none"/></g>'),
    note="24×24, stroke 2, currentColor; aria-label Terkunci")

put("icons", "U02", "hh_ui_unlock_v01.svg",
    svg("0 0 24 24",
        '<title>Terbuka</title>' + G +
        '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 7.6-1.7"/>'
        '<circle cx="12" cy="16" r="1.2" fill="currentColor" stroke="none"/></g>'),
    note="pasangan U01, batang terangkat")

put("icons", "U03", "hh_ui_found_v01.svg",
    svg("0 0 24 24",
        '<title>Ditemukan</title>' + G + '<circle cx="12" cy="12" r="9"/><path d="M8 12.6l2.6 2.6L16 9.8"/></g>'),
    note="centang di dalam lingkaran tipis")

put("icons", "U04", "hh_ui_sound_on_v01.svg",
    svg("0 0 24 24",
        '<title>Suara aktif</title>' + G +
        '<path d="M4 9.5v5h3.5l4.5 3.5v-12L7.5 9.5H4z"/><path d="M15.5 9a4.5 4.5 0 0 1 0 6"/><path d="M18 6.5a8 8 0 0 1 0 11"/></g>'),
    note="pengeras suara dengan gelombang")

put("icons", "U04", "hh_ui_mute_v01.svg",
    svg("0 0 24 24",
        '<title>Bisu</title>' + G +
        '<path d="M4 9.5v5h3.5l4.5 3.5v-12L7.5 9.5H4z"/><path d="M16 9.5l4.5 5M20.5 9.5l-4.5 5"/></g>'),
    note="gelombang hilang, garis miring; bukan warna merah")

put("icons", "U05", "hh_ui_hotspot_ring_v01.svg",
    svg("0 0 48 48",
        '<title>Titik hotspot</title><circle cx="24" cy="24" r="15" stroke="%s" stroke-width="2"/>'
        '<circle cx="24" cy="24" r="4.5" fill="%s"/>' % (BIRU, KERTAS)),
    note="48×48, cincin biru-monitor, titik kertas-berita; denyut diatur CSS (1,8 s)")

put("icons", "U06", "hh_ui_skip_intro_v01.svg",
    svg("0 0 24 24",
        '<title>Lewati intro</title>'
        '<path d="M4 6l7 6-7 6V6z" fill="currentColor"/><path d="M12 6l7 6-7 6V6z" fill="currentColor"/>'
        '<rect x="21" y="6" width="2" height="12" fill="currentColor"/>'),
    note="segitiga ganda ke kanan; tombol ditambah teks Lewati intro")

# ---------------------------------------------------------------- T01–T03 part topeng (kanvas 1024, jangkar T04)
LENS = (512, 400)
GLINT = "M%.0f %.0f L%.0f %.0f L%.0f %.0f L%.0f %.0f Z" % (438, 330, 500, 298, 524, 342, 462, 374)
put("mask", "T01", "hh_mask_lens_standar_v01.svg",
    svg("0 0 1024 1024",
        '<circle cx="512" cy="400" r="160" fill="%s"/><circle cx="512" cy="400" r="160" stroke="%s" stroke-width="10"/>'
        '<path d="%s" fill="%s"/>' % (INK, BETON, GLINT, BIRU),
        "Lensa standar"),
    note="kanvas 1024, lensa di jangkar {512,400}; glint satu bentuk biru-monitor")

put("mask", "T01", "hh_mask_lens_inframerah_v01.svg",
    svg("0 0 1024 1024",
        '<circle cx="512" cy="400" r="160" fill="%s"/><circle cx="512" cy="400" r="160" stroke="%s" stroke-width="10"/>'
        '<circle cx="512" cy="400" r="136" stroke="%s" stroke-width="5"/>'
        '<path d="%s" fill="%s"/>' % (INK, BETON, REC, GLINT, BIRU),
        "Lensa inframerah"),
    note="cincin rec tipis di tepi lensa")

put("mask", "T01", "hh_mask_lens_retak_v01.svg",
    svg("0 0 1024 1024",
        '<circle cx="512" cy="400" r="160" fill="%s"/><circle cx="512" cy="400" r="160" stroke="%s" stroke-width="10"/>'
        '<path d="%s" fill="%s"/>'
        '<path d="M512 400 L556 348 L538 312 M556 348 L604 366 L594 412 L622 430 M556 348 L520 330" '
        'stroke="%s" stroke-width="4" stroke-linecap="round"/>' % (INK, BETON, GLINT, BIRU, KERTAS),
        "Lensa retak"),
    note="garis retak kertas-berita (tinta di atas kaca #0C1418 tidak terbaca)")

put("mask", "T02", "hh_mask_antena_tegak_v01.svg",
    svg("0 0 1024 1024",
        '<title>Antena pendek tegak</title>'
        '<path d="M690 256 V128" stroke="%s" stroke-width="24" stroke-linecap="round"/>'
        '<path d="M690 256 V128" stroke="%s" stroke-width="14" stroke-linecap="round"/>'
        '<circle cx="690" cy="120" r="12" fill="%s" stroke="%s" stroke-width="5"/>' % (INK, BETON, BETON, INK),
        "Antena tegak"),
    note="satu batang, jangkar {690,250}, tinggi 136 satuan (≤ 1/2 tinggi topeng)")

put("mask", "T02", "hh_mask_antena_sayap_v01.svg",
    svg("0 0 1024 1024",
        '<title>Antena sayap</title>'
        '<path d="M690 252 L642 128 M690 252 L738 128" stroke="%s" stroke-width="24" stroke-linecap="round"/>'
        '<path d="M690 252 L642 128 M690 252 L738 128" stroke="%s" stroke-width="13" stroke-linecap="round"/>' % (INK, BETON),
        "Antena sayap"),
    note="dua batang miring, jangkar sama")

for nm, col, label in (("biru", BIRU, "biru-monitor"), ("beton", "#465A63", "beton-basah lebih muda"), ("sodium", SODIUM, "lampu-sodium")):
    put("mask", "T03", "hh_mask_pita_%s_v01.svg" % nm,
        svg("0 0 1024 1024",
            '<path d="M250 312 Q512 284 774 312 L774 348 Q512 322 250 348 Z" fill="%s"/>' % col,
            "Pita " + label),
        note="pita melintang pelipis y≈310–348, %s" % label)

# ---------------------------------------------------------------- J03 stempel, J05 sticky
def stamp(text, col, box, size, rot=-4, ls=4):
    b = ''
    if box:
        b = '<rect x="6" y="6" width="308" height="108" rx="3" stroke="%s" stroke-width="6"/>' % col
    return ('<g transform="rotate(%d 160 60)">%s'
            '<text x="160" y="%d" text-anchor="middle" font-family="%s" font-weight="800" font-size="%d" letter-spacing="%d" fill="%s">%s</text></g>'
            % (rot, b, 60 + size * 0.34, FONT, size, ls, col, text))


put("journal", "J03", "hh_journal_stempel_classified_v01.svg",
    svg("0 0 320 120", stamp("CLASSIFIED", INK, True, 44), "Stempel CLASSIFIED"), note="tinta #0C1418, bingkai")
put("journal", "J03", "hh_journal_stempel_classified_rec_v01.svg",
    svg("0 0 320 120", stamp("CLASSIFIED", REC, True, 44), "Stempel CLASSIFIED — akses ditolak"), note="rec, hanya untuk Sector 7")
put("journal", "J03", "hh_journal_stempel_redacted_v01.svg",
    svg("0 0 320 120", stamp("REDACTED", INK, False, 50, ls=6), "Stempel REDACTED"), note="tanpa bingkai")

put("journal", "J05", "hh_journal_sticky_v01.svg",
    svg("0 0 256 256",
        '<path d="M16 16H240V198L198 240H16Z" fill="%s" stroke="%s" stroke-width="3"/>'
        '<path d="M198 240V198H240Z" fill="%s" stroke="%s" stroke-width="3" stroke-linejoin="round"/>' % (KERTAS, INK, "#B8B2A2", INK),
        "Sticky note"),
    note="256×256, sudut terlipat; teks di luar SVG memakai Public Sans")
put("journal", "J05", "hh_journal_sticky_gelap_v01.svg",
    svg("0 0 256 256",
        '<path d="M16 16H240V198L198 240H16Z" fill="%s" stroke="%s" stroke-width="3"/>'
        '<path d="M198 240V198H240Z" fill="%s" stroke="%s" stroke-width="3" stroke-linejoin="round"/>' % ("#B8B2A2", INK, "#9A958A", INK),
        "Sticky note gelap"),
    note="varian lebih gelap")

# ---------------------------------------------------------------- manifest
mp = os.path.join(PUB, "_manifest.json")
old = {}
if os.path.exists(mp):
    old = json.load(open(mp, encoding="utf-8"))
old.update({m["file"]: m for m in MAN})
json.dump(old, open(mp, "w", encoding="utf-8"), indent=1)
print("SVG selesai:", len(MAN), "berkas")
