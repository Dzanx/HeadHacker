# Dokumen Aset HeadHacker

> Induk: `docs/ASET-2D-AUDIO.md` (spesifikasi E/F/G/T/J/U/K/L/M/N/P) dan `HEADHACKER_WEB_CONTEXT.md` bagian 8 (3D: A/B/C/D).
> Berkas 2D & audio ada di `public/headhacker/<kategori>/`; berkas 3D ada di `HeadHacker-Assets/assets/` (di luar repo).
> Tabel di dokumen ini **dihasilkan otomatis** dari `public/headhacker/_manifest.json` oleh `tools/assets/gen_doc.py`.
> Generator: `tools/assets/gen_svg.py`, `gen_png.py`, `gen_audio.py`.

## Legenda

| Tanda | Arti |
|---|---|
| ✅ | Dibuat oleh generator: berkas ada, dalam anggaran, mengikuti palet & arah visual |
| 🟡 | Sebagian: versi awal ada, spesifikasi belum lengkap (mis. masih WAV, 2 dari 4 view) |
| ⬜ | Belum: butuh art manual / render engine / ffmpeg |

## Ringkasan

| Kategori | Folder | Berkas jadi | Sebagian | Catatan |
|---|---|---|---|---|
| E — Intro & efek layar | `public/headhacker/screen/` | 5 | 2 | sebagian |
| F — Branding | `public/headhacker/brand/` | 12 | 0 | selesai |
| G — Karakter 2D | `public/headhacker/chars/` | 8 | 0 | selesai |
| T — Kustomisasi topeng | `public/headhacker/mask/` | 8 | 0 | selesai |
| J — Journal & dokumen | `public/headhacker/journal/` | 7 | 0 | selesai |
| U — Ikon & HUD | `public/headhacker/icons/` | 7 | 0 | selesai |
| K — Audio | `public/headhacker/audio/` | 6 | 5 | sebagian |
| L — Latar dunia 2045 | `public/headhacker/world/` | 6 | 0 | selesai |
| M — Toko | `public/headhacker/shop/` | 6 | 0 | selesai |
| N — Galeri & proses | `public/headhacker/gallery/` | 0 | 0 | belum ada |
| 3D — A/B/C/D (P0) | `HeadHacker-Assets/assets/` | 9 aset | — | lihat bagian 3D di bawah |
| P01–P07 FBX Unity | — | — | — | di luar cakupan web |

Total berkas 2D/audio di manifest: **72** (65 dibuat, 7 sebagian).

## Palet & aturan yang dipakai generator

| Hal | Nilai |
|---|---|
| Token | `#121C22` malam-hujan · `#2A363C` beton-basah · `#D9D3C3` kertas-berita · `#6FA8C7` biru-monitor · `#F2A33A` lampu-sodium · `#E4382C` rec · tinta `#0C1418` |
| Turunan yang dipakai | `#B9B3A5` / `#8C8B80` (kertas kusam & pita tengah) · `#465A63` (beton lebih muda) · `#1A2A33` (genangan/bayangan) · `#B5A78E` (kardus) · `#345B70` / `#55646B` (layar redup/mati) — semuanya turunan token, bukan aksen baru |
| rec | hanya titik REC, lensa inframerah, cincin kamera di poster, stempel Sector 7 |
| lampu-sodium | maksimal satu elemen per gambar (lampu poster, pin poster, segel Special Edition, LED) |
| Nama berkas | `hh_<kategori>_<nama>_v01.<ext>` (ikon UI: `hh_ui_<nama>_v01.svg`; brand: `hh_brand_…`; app icon: nama standar PWA) |
| Font di gambar | **sementara** Arial Black / Segoe UI / Consolas (pengganti Archivo / Public Sans / monospace) karena font web dimuat lewat `next/font`; lisensi tercatat di tabel bawah |

## 3D — aset game (Unity) & web (R3F) — sudah dibuat sebelumnya

| Kode | Berkas | Tris (anggaran) | Ukuran | Draw call web | Status |
|---|---|---|---|---|---|
| A01 | `HeadHacker-Assets/assets/<folder>/hh_a01_crt_cembung_v01.glb` | 1.728 (≤8k) | 77 KB | 4 | ✅ GLB + uji scene three.js; preset web `00-pipeline/web/hhPresets.js`, Unity `00-pipeline/unity/Shaders` + `Scripts` (belum dikompilasi di Unity) |
| A02 | `HeadHacker-Assets/assets/<folder>/hh_a02_monitor_modular_v01.glb` | 88 (≤1,5k/unit) | 12 KB | 4 | ✅ GLB + uji scene three.js; preset web `00-pipeline/web/hhPresets.js`, Unity `00-pipeline/unity/Shaders` + `Scripts` (belum dikompilasi di Unity) |
| A03 | `HeadHacker-Assets/assets/<folder>/hh_a03_kamera_cctv_v01.glb` | 1.134 (≤6k) | 56 KB | 7 | ✅ GLB + uji scene three.js; preset web `00-pipeline/web/hhPresets.js`, Unity `00-pipeline/unity/Shaders` + `Scripts` (belum dikompilasi di Unity) |
| A07 | `HeadHacker-Assets/assets/<folder>/hh_a07_diorama_gang_v01.glb` | 660 (≤25k) | 42 KB | 15 | ✅ GLB + uji scene three.js; preset web `00-pipeline/web/hhPresets.js`, Unity `00-pipeline/unity/Shaders` + `Scripts` (belum dikompilasi di Unity) |
| B01 | `HeadHacker-Assets/assets/<folder>/hh_b01_pintu_hideout_v01.glb` | 84 (≤6k) | 11 KB | 5 | ✅ GLB + uji scene three.js; preset web `00-pipeline/web/hhPresets.js`, Unity `00-pipeline/unity/Shaders` + `Scripts` (belum dikompilasi di Unity) |
| B04 | `HeadHacker-Assets/assets/<folder>/hh_b04_paket_v01.glb` | 48 (≤2k) | 9 KB | 6 | ✅ GLB + uji scene three.js; preset web `00-pipeline/web/hhPresets.js`, Unity `00-pipeline/unity/Shaders` + `Scripts` (belum dikompilasi di Unity) |
| B05 | `HeadHacker-Assets/assets/<folder>/hh_b05_topeng_v01.glb` | 2.862 (≤12k) | 119 KB | 8 | ✅ GLB + uji scene three.js; preset web `00-pipeline/web/hhPresets.js`, Unity `00-pipeline/unity/Shaders` + `Scripts` (belum dikompilasi di Unity) |
| B06 | `HeadHacker-Assets/assets/<folder>/hh_b06_perangkat_buku_v01.glb` | 48 (≤4k) | 10 KB | 7 | ✅ GLB + uji scene three.js; preset web `00-pipeline/web/hhPresets.js`, Unity `00-pipeline/unity/Shaders` + `Scripts` (belum dikompilasi di Unity) |
| B07 | `HeadHacker-Assets/assets/<folder>/hh_b07_siluet_v01.glb` | 2.380 (≤3k) | 98 KB | 2 | ✅ GLB + uji scene three.js; preset web `00-pipeline/web/hhPresets.js`, Unity `00-pipeline/unity/Shaders` + `Scripts` (belum dikompilasi di Unity) |

Detail per aset 3D (bagian, material, atlas, pivot) belum ditulis ke `reports/` — masih utang dari sesi sebelumnya.

## E — Intro & efek layar

| Kode | Aset | Status | Berkas | Ukuran | Anggaran | Catatan |
|---|---|---|---|---|---|---|
| E01 | Tampilan CCTV 4 view | 🟡 | `screen/hh_screen_cctv_gang_v01.webp` | 6 KB | 176 KB | view gang dari diorama A07 (render three.js 1920×1080, dipotong 16:9 1280×720); 2 view lagi (lobi, koridor) butuh render adegan 3D yang belum ada; 2 view (gang, Hideout) diambil dari render A07 & B01 |
|  |  |  | `screen/hh_screen_cctv_hideout_v01.webp` | 5 KB | 176 KB | view depan Hideout dari pintu B01 (render three.js 1920×1080, 1280×720); 2 view lagi (lobi, koridor) butuh render adegan 3D yang belum ada; 2 view (gang, Hideout) diambil dari render A07 & B01 |
| E02 | Overlay noise + timestamp | ✅ | `screen/hh_screen_noise_tile_v01.webp` | 41 KB | 293 KB | tile 256×256 grain RGBA, alpha 26 ≈ 0,10 (WebP agar ≤ 80 KB) |
|  |  |  | `screen/hh_screen_overlay_v01.png` | 10 KB | 293 KB | 1280×720 transparan: timecode kiri atas, REC kanan atas, nomor kamera kanan bawah |
| E03 | Efek glitch & transisi | ⬜ | — | — | — | komponen CSS/shader (clip-path + offset), bukan berkas gambar |
| E04 | Font monospace CMD | ⬜ | — | — | — | font dipasang lewat next/font (pilih JetBrains Mono / IBM Plex Mono / Space Mono), catat di tabel lisensi |
| E05 | Sosok meletakkan paket | ⬜ | — | — | — | butuh keyframe siluet / video — bisa memakai model 3D B07 |
| E06 | Naskah boot CMD | ✅ | `anim/hh_anim_intro_boot_v01.webp` | 311 KB | — | intro boot CMD dari naskah E06 (AniCraft): 960x540, 24 fps, 7,0 dtk, sekali main; sumber 00-pipeline/anim; font Consolas (sementara) |
|  |  |  | `anim/hh_anim_intro_boot_v01.apng` | 218 KB | — | fallback APNG untuk intro (warna penuh, sekali main) |
|  |  |  | `anim/hh_anim_intro_boot_v01_poster.png` | 38 KB | — | frame akhir intro: poster / prefers-reduced-motion |

## F — Branding

| Kode | Aset | Status | Berkas | Ukuran | Anggaran | Catatan |
|---|---|---|---|---|---|---|
| F01 | Logo & wordmark HEADHACKER | ✅ | `brand/hh_brand_icon_v01.svg` | 458 B | 8 KB | ikon saja 64×64, satu warna kertas-berita + aksen biru-monitor |
|  |  |  | `brand/hh_brand_icon_gelap_v01.svg` | 409 B | 8 KB | varian untuk latar kertas-berita |
|  |  |  | `brand/hh_brand_logo_v01.svg` | 662 B | 8 KB | lockup horizontal 520×96; <text> pakai Archivo — outline sebelum produksi |
|  |  |  | `brand/hh_brand_logo_gelap_v01.svg` | 439 B | 8 KB | lockup untuk latar kertas-berita |
| F02 | Favicon | ✅ | `brand/favicon.ico` | 2 KB | 293 KB | 32/16 px, turunan ikon F01 |
|  |  |  | `brand/icon-192.png` | 7 KB | 293 KB | manifest PWA |
|  |  |  | `brand/icon-512.png` | 3 KB | 293 KB | manifest PWA |
|  |  |  | `brand/apple-touch-icon.png` | 7 KB | 293 KB | 180×180 |
| F03 | Gambar OG 1200×630 | ✅ | `brand/hh_brand_og_v01.png` | 36 KB | 293 KB | 1200×630, judul kiri + ikon kanan, teks di dalam 80% tengah |
| F04 | Layar loading | ✅ | `anim/hh_anim_cmd_loading_v01.webp` | 28 KB | — | loader CMD 'memuat kanal kamera' (AniCraft): 520x136, loop 2,0 dtk, REC + kursor kedip 1 Hz, luar panel transparan; komponen F04 dengan persentase asli tetap terpisah |
|  |  |  | `anim/hh_anim_cmd_loading_v01.apng` | 13 KB | — | fallback APNG untuk loader CMD |
|  |  |  | `anim/hh_anim_cmd_loading_v01_poster.png` | 10 KB | — | frame poster loader (titik penuh) / prefers-reduced-motion |

## G — Karakter 2D

| Kode | Aset | Status | Berkas | Ukuran | Anggaran | Catatan |
|---|---|---|---|---|---|---|
| G01 | Concept sheet Head | ✅ | `chars/hh_char_concept_head_v01.png` | 138 KB | 586 KB | 3000×2000: depan/samping/belakang + 3 sketsa ekspresi; versi vektor belum |
| G02 | Varian topeng (3) | ✅ | `chars/hh_char_topeng_utuh_v01.png` | 15 KB | 586 KB | 1024×1024 transparan, posisi & pencahayaan identik antar varian |
|  |  |  | `chars/hh_char_topeng_kerok_v01.png` | 15 KB | 586 KB | 1024×1024 transparan, posisi & pencahayaan identik antar varian |
|  |  |  | `chars/hh_char_topeng_retak_v01.png` | 16 KB | 586 KB | 1024×1024 transparan, posisi & pencahayaan identik antar varian |
| G03 | Avatar Operator | ✅ | `chars/hh_char_avatar_operator_v01.png` | 5 KB | 586 KB | 512×512 transparan, tanpa wajah, biru-monitor di atas malam-hujan |
|  |  |  | `chars/hh_char_avatar_operator_r_v01.png` | 6 KB | 586 KB | salinan geser kanal untuk glitch CSS |
|  |  |  | `chars/hh_char_avatar_operator_b_v01.png` | 6 KB | 586 KB | salinan geser kanal untuk glitch CSS |
| G04 | Emblem Silent Watch | ✅ | `chars/hh_char_emblem_silentwatch_v01.svg` | 526 B | 4 KB | iris diafragma 6 bilah, monokrom currentColor, 64×64 |
| G05 | Potret Killya | ⬜ | — | — | — | potret art manual; menyentuh lore yang belum diputuskan |

## T — Kustomisasi topeng

| Kode | Aset | Status | Berkas | Ukuran | Anggaran | Catatan |
|---|---|---|---|---|---|---|
| T01 | Lensa (3 varian) | ✅ | `mask/hh_mask_lens_standar_v01.svg` | 295 B | — | kanvas 1024, lensa di jangkar {512,400}; glint satu bentuk biru-monitor |
|  |  |  | `mask/hh_mask_lens_inframerah_v01.svg` | 367 B | — | cincin rec tipis di tepi lensa |
|  |  |  | `mask/hh_mask_lens_retak_v01.svg` | 442 B | — | garis retak kertas-berita (tinta di atas kaca #0C1418 tidak terbaca) |
| T02 | Antena (2 varian) | ✅ | `mask/hh_mask_antena_tegak_v01.svg` | 393 B | — | satu batang, jangkar {690,250}, tinggi 136 satuan (≤ 1/2 tinggi topeng) |
|  |  |  | `mask/hh_mask_antena_sayap_v01.svg` | 347 B | — | dua batang miring, jangkar sama |
| T03 | Pita warna (3 varian) | ✅ | `mask/hh_mask_pita_biru_v01.svg` | 195 B | — | pita melintang pelipis y≈310–348, biru-monitor |
|  |  |  | `mask/hh_mask_pita_beton_v01.svg` | 205 B | — | pita melintang pelipis y≈310–348, beton-basah lebih muda |
|  |  |  | `mask/hh_mask_pita_sodium_v01.svg` | 195 B | — | pita melintang pelipis y≈310–348, lampu-sodium |
| T04 | Sistem slot & jangkar | ⬜ | — | — | — | spesifikasi slot: lihat catatan di bawah |

## J — Journal & dokumen

| Kode | Aset | Status | Berkas | Ukuran | Anggaran | Catatan |
|---|---|---|---|---|---|---|
| J01 | Tekstur kertas | ✅ | `journal/hh_journal_kertas_tile_v01.webp` | 6 KB | 78 KB | tile 512×512 seamless (noise acak rendah), overlay opacity 0,05–0,08 (WebP agar ≤ 80 KB) |
| J02 | Sampul kulit | ⬜ | — | — | — | sampul kulit butuh art manual (belum) |
| J03 | Stempel CLASSIFIED / REDACTED | ✅ | `journal/hh_journal_stempel_classified_v01.svg` | 411 B | 8 KB | tinta #0C1418, bingkai |
|  |  |  | `journal/hh_journal_stempel_classified_rec_v01.svg` | 429 B | 8 KB | rec, hanya untuk Sector 7 |
|  |  |  | `journal/hh_journal_stempel_redacted_v01.svg` | 322 B | 8 KB | tanpa bingkai |
| J04 | Foto polaroid (3) | ⬜ | — | — | — | 3 foto polaroid butuh art manual (belum) |
| J05 | Sticky note | ✅ | `journal/hh_journal_sticky_v01.svg` | 296 B | 8 KB | 256×256, sudut terlipat; teks di luar SVG memakai Public Sans |
|  |  |  | `journal/hh_journal_sticky_gelap_v01.svg` | 302 B | 8 KB | varian lebih gelap |
| J06 | Halaman Sector 7 tersensor | ✅ | `journal/hh_journal_sector7_v01.png` | 645 KB | — | 1200×1600; sensor berupa bidang #0C1418, bukan blur; tidak ada isi asli di berkas |

## U — Ikon & HUD

| Kode | Aset | Status | Berkas | Ukuran | Anggaran | Catatan |
|---|---|---|---|---|---|---|
| U01 | Ikon terkunci | ✅ | `icons/hh_ui_lock_v01.svg` | 347 B | 4 KB | 24×24, stroke 2, currentColor; aria-label Terkunci |
| U02 | Ikon terbuka | ✅ | `icons/hh_ui_unlock_v01.svg` | 348 B | 4 KB | pasangan U01, batang terangkat |
| U03 | Ikon ✓ ditemukan | ✅ | `icons/hh_ui_found_v01.svg` | 261 B | 4 KB | centang di dalam lingkaran tipis |
| U04 | Ikon mute / unmute | ✅ | `icons/hh_ui_sound_on_v01.svg` | 316 B | 4 KB | pengeras suara dengan gelombang |
|  |  |  | `icons/hh_ui_mute_v01.svg` | 279 B | 4 KB | gelombang hilang, garis miring; bukan warna merah |
| U05 | Cincin hotspot | ✅ | `icons/hh_ui_hotspot_ring_v01.svg` | 221 B | 4 KB | 48×48, cincin biru-monitor, titik kertas-berita; denyut diatur CSS (1,8 s) |
| U06 | Ikon lewati intro | ✅ | `icons/hh_ui_skip_intro_v01.svg` | 263 B | 4 KB | segitiga ganda ke kanan; tombol ditambah teks Lewati intro |

## K — Audio

| Kode | Aset | Status | Berkas | Ukuran | Anggaran | Catatan |
|---|---|---|---|---|---|---|
| K01 | Ambient hujan | 🟡 | `audio/hh_audio_amb_hujan_v01.wav` | 5168 KB **di atas anggaran** | 1172 KB | WAV stereo 30 dtk; OGG/Opus belum (ffmpeg tidak ada); baru WAV (ffmpeg tidak terpasang → OGG/Opus belum) |
| K02 | Ambient kota malam | 🟡 | `audio/hh_audio_amb_kota_v01.wav` | 3445 KB **di atas anggaran** | 977 KB | WAV mono 40 dtk; sirine samar di detik 14–19; OGG belum; baru WAV → OGG belum |
| K03 | Dengung CRT | 🟡 | `audio/hh_audio_crt_hum_v01.wav` | 431 KB **di atas anggaran** | 195 KB | loop 5 dtk (275 siklus 55 Hz = bulat), desis listrik tipis; WAV melebihi anggaran -> perlu OGG/Opus |
| K04 | Klik UI | ✅ | `audio/hh_audio_ui_klik_v01.wav` | 5 KB | 29 KB | 60 ms, kering tanpa gema, puncak −3 dBFS |
| K05 | Hover UI | ✅ | `audio/hh_audio_ui_hover_v01.wav` | 3 KB | 20 KB | 35 ms, lebih tinggi & pelan dari K04 |
| K06 | Chime discovery | ✅ | `audio/hh_audio_chime_discovery_v01.wav` | 52 KB | 78 KB | 600 ms, C5 → G5, hangat (satu-satunya SFX yang enak didengar) |
| K07 | Balik halaman | ✅ | `audio/hh_audio_halaman_v01.wav` | 28 KB | 78 KB | 320 ms, desis kertas (noise tersaring), bukan bunyi digital |
| K08 | Ketikan terminal | 🟡 | `audio/hh_audio_terminal_ketik_v01.wav` | 129 KB **di atas anggaran** | 59 KB | loop 1,5 dtk, 9 ketukan mekanik pelan; WAV melebihi anggaran -> perlu OGG/Opus |
| K09 | Pintu berderit | ✅ | `audio/hh_audio_pintu_derit_v01.wav` | 86 KB | 146 KB | 1000 ms, logam tua satu nada turun, tanpa jumpscare |
| K10 | BGM loop | 🟡 | `audio/hh_audio_bgm_loop_v01.wav` | 5168 KB **di atas anggaran** | 1465 KB | WAV mono 60 dtk (pad A2/E3/C4 + motif naik); OGG belum; baru WAV → OGG belum |
| K11 | Bunyi paket | ✅ | `audio/hh_audio_paket_v01.wav` | 56 KB | 98 KB | 650 ms: lakban (noise), kardus (thud 95 Hz), denting logam 1,76 kHz |

## L — Latar dunia 2045

| Kode | Aset | Status | Berkas | Ukuran | Anggaran | Catatan |
|---|---|---|---|---|---|---|
| L01 | Skyline kota — kontras kaya & miskin | ✅ | `world/hh_world_skyline_l01_v01.webp` | 38 KB | 391 KB | 2560×1080 komposit; 3 lapisan terpisah (jauh/sedang/dekat) tersedia sebagai PNG transparan |
|  |  |  | `world/hh_world_skyline_lapisan_jauh_v01.png` | 12 KB | 391 KB | lapisan transparan 2560×1080 |
|  |  |  | `world/hh_world_skyline_lapisan_sedang_v01.png` | 16 KB | 391 KB | lapisan transparan 2560×1080 |
|  |  |  | `world/hh_world_skyline_lapisan_dekat_v01.png` | 12 KB | 391 KB | lapisan transparan 2560×1080 |
| L02 | Poster satir Indonesia Emas | ✅ | `world/hh_world_poster_emas_v01.png` | 50 KB | 391 KB | 1024×1536, poster fiktif datar; tanpa simbol/lembaga/pejabat nyata |
| L03 | Ticker berita | ⬜ | — | — | — | komponen ticker (data headline ada di kode, belum ditulis) |
| L04 | Kartu registri NVR-0741 | ✅ | `world/hh_world_kartu_registri_v01.png` | 31 KB | 293 KB | 1024×648; barcode dekoratif (tidak memuat data); chip sodium; tanpa arti NVR-0741 |
| L05 | Kliping berita koran | ⬜ | — | — | — | kliping koran butuh art manual (belum) |

## M — Toko

| Kode | Aset | Status | Berkas | Ukuran | Anggaran | Catatan |
|---|---|---|---|---|---|---|
| M01 | Mockup kaos | ✅ | `shop/hh_shop_kaos_v01.webp` | 8 KB | 146 KB | 1200×1200; kaos beton-basah, wordmark dada kiri, tanpa model |
| M02 | Mockup poster | ✅ | `shop/hh_shop_poster_v01.webp` | 23 KB | 293 KB | 1200×1200; poster L02 di dinding beton-basah, satu pin |
| M03 | Mockup stiker | ✅ | `shop/hh_shop_stiker_v01.webp` | 33 KB | 293 KB | 1200×1200; 4 potongan stiker di atas kertas-berita dengan garis potong putus-putus |
| M04 | Thumbnail wallpaper pack | ✅ | `shop/hh_shop_wallpaper_pack_v01.webp` | 26 KB | 293 KB | 1200×1200; kisi 2×2 dari L01, A07, B01, A01 (label ditulis UI) |
| M05 | Thumbnail art pack | ✅ | `shop/hh_shop_art_pack_v01.webp` | 46 KB | 293 KB | 1200×1200; tumpukan concept sheet, poster, topeng di atas meja kardus |
| M06 | Sampul Special Edition | ✅ | `shop/hh_shop_special_edition_v01.webp` | 18 KB | 293 KB | 1200×1600; topeng kanan, ruang judul kiri, pita + segel sodium (satu-satunya produk hangat dominan) |

## N — Galeri & proses

| Kode | Aset | Status | Berkas | Ukuran | Anggaran | Catatan |
|---|---|---|---|---|---|---|
| N01 | Screenshot gameplay | ⬜ | — | — | — | butuh screenshot dari build game Unity |
| N02 | Concept art | ⬜ | — | — | — | concept art tambahan (belum) |
| N03 | Sketsa & render WIP | ⬜ | — | — | — | tangkapan WIP dari Blender (belum) |
| N04 | Video teaser | ⬜ | — | — | — | video teaser butuh render + ffmpeg |

## Catatan keputusan (menyimpang dari spesifikasi, disengaja)

- **T04 / T01–T03:** part topeng memakai satu kanvas `viewBox="0 0 1024 1024"` dengan jangkar yang sama seperti contoh T04 (`lens {512,400}`, `antenna {690,250}`, `band {512,310}`), bukan 512×512 terpisah — supaya bisa ditumpuk tanpa perhitungan posisi. Ditulis di `config/mask.js` saat fitur kustomisasi dikerjakan.
- **T01 retak:** garis retak memakai `kertas-berita`, bukan `#0C1418`, karena tinta di atas kaca `#0C1418` tidak terbaca.
- **J01 & E02 noise:** disimpan WebP (bukan PNG) supaya tile ≤ 80 KB.
- **K01/K02/K10:** masih WAV karena `ffmpeg` tidak terpasang di mesin build (OGG/Opus belum bisa dibuat). WAV jauh di atas anggaran OGG — konversi diperlukan sebelum rilis.
- **G01/G02/L02/M0x:** dibuat dengan menggambar bentuk datar (PIL), jadi garis & proporsi adalah aproksimasi dari model 3D B05 — bukan concept art tangan.

## Tabel lisensi (diisi saat aset pihak ketiga dipakai)

| Aset | Jenis | Sumber / pembuat | Lisensi | Atribusi wajib? | Dipakai di |
|---|---|---|---|---|---|
| E04 font monospace | Font | belum dipilih (kandidat: JetBrains Mono / IBM Plex Mono / Space Mono) | SIL OFL 1.1 | sertakan file lisensi | terminal, boot CMD |
| Ikon UI U01–U06 | Ikon | digambar sendiri (bentuk geometris, tanpa library) | milik proyek | tidak | U01–U06 |
| K01–K11 | Audio | disintesis sendiri (`gen_audio.py`, numpy) | milik proyek | tidak | ambient, SFX, BGM |
| Font gambar 2D | Font | Arial Black, Segoe UI, Consolas (font sistem Windows, hanya untuk raster) | font sistem — jangan didistribusikan ulang | — | gambar 2D statis |
| Archivo, Public Sans | Font | Google Fonts | SIL OFL 1.1 | sertakan file lisensi | seluruh situs (lewat next/font) |

## Ceklis pengerjaan

- [ ] **Intro & efek layar** — selesai: E02, E06; sebagian: E01
- [x] **Branding** — selesai: F01, F02, F03, F04
- [ ] **Karakter 2D** — selesai: G01, G02, G03, G04
- [ ] **Kustomisasi topeng** — selesai: T01, T02, T03
- [ ] **Journal & dokumen** — selesai: J01, J03, J05, J06
- [x] **Ikon & HUD** — selesai: U01, U02, U03, U04, U05, U06
- [ ] **Audio** — selesai: K04, K05, K06, K07, K09, K11; sebagian: K01, K02, K03, K08, K10
- [ ] **Latar dunia 2045** — selesai: L01, L02, L04
- [x] **Toko** — selesai: M01, M02, M03, M04, M05, M06
- [ ] **Galeri & proses** — selesai: —

