# Spesifikasi Aset 2D, Audio & Pendukung — HeadHacker Web

> Pendamping `HEADHACKER_WEB_CONTEXT.md` (bagian 8–9) dan `ROADMAP-TODO.md`.
> Aset 3D memakai kode **A/B/C/D** (lihat dokumen konteks bagian 8.3). Dokumen ini memakai kode **E, F, G, T, J, U, K, L, M, N, P** untuk aset non-3D.
>
> Cara baca tiap entri: **Dipakai di** (letak di situs/fase) · **Isi & teknis** (apa yang digambar, ukuran, format) · **Arah visual** (warna, garis, suasana) · **Selesai kalau** (syarat terima).

## Aturan global (berlaku untuk semua aset di dokumen ini)

| Hal | Aturan |
|---|---|
| Warna | Hanya enam token: `#121C22` malam-hujan · `#2A363C` beton-basah · `#D9D3C3` kertas-berita · `#6FA8C7` biru-monitor · `#F2A33A` lampu-sodium · `#E4382C` rec. Tinta/garis memakai `#0C1418`, bukan hitam murni |
| Pemakaian warna | `rec` hanya untuk REC, bahaya, galat. `lampu-sodium` maksimal satu elemen per layar (harapan). Tidak ada aksen ketujuh |
| Gaya | Warna datar, garis tinta tegas, bayangan bertingkat keras (2–3 pita). Tanpa gradien dekoratif, glow, blur, atau kaca buram |
| Garis | Satu ketebalan per keluarga: 2 px pada kanvas 24 px untuk ikon; 2–3 px untuk ilustrasi skala layar |
| Format | Ikon, logo, stempel, emblem → **SVG**. Gambar → **WebP** (q80–85). Audio → **OGG/Opus** (cadangan WAV untuk SFX pendek). Video pendek → **WebM/MP4** |
| Nama berkas | `hh_<kategori>_<nama>_v01.<ext>`, huruf kecil, garis bawah. Contoh: `hh_icon_lock_v01.svg` |
| Anggaran ukuran | SVG ikon ≤ 4 KB · OG ≤ 300 KB · tekstur tile ≤ 80 KB · SFX ≤ 120 KB · loop ambient ≤ 1,2 MB |
| Teks | Bahasa Indonesia, kapital kalimat, tanpa emoji. Tidak ada lorem |
| Font | Hanya tiga peran: **Archivo** (judul), **Public Sans** (isi), satu **monospace** untuk teks di dalam dunia (E04). Tidak ada keluarga keempat |
| Lisensi | Setiap aset pihak ketiga dicatat: nama, sumber, lisensi, atribusi (tabel di bagian akhir) |
| Dilarang | Foto stok generik, ilustrasi 3D gumpalan, ikon campur dari banyak keluarga, emoji sebagai ikon antarmuka |

**Arti prioritas:** **Tinggi** = dipakai fitur inti/sidang, kerjakan lebih dulu. **Sedang** = menambah kualitas, boleh dipotong kalau waktu habis. **Rendah** = hanya kalau semua sudah beres.

---

## Ringkasan

| Kode | Aset | Prioritas | Fase |
|---|---|---|---|
| E01–E06 | Aset intro & efek layar (CCTV, overlay, glitch, font CMD, sosok paket, naskah boot) | Tinggi | 4 |
| F01–F04 | Branding (logo, favicon, OG, layar loading) | Tinggi | 2 |
| G01–G05 | Karakter 2D (concept sheet Head, varian topeng, Operator, emblem Silent Watch, Killya) | Tinggi | 2 |
| T01–T04 | Kustomisasi topeng (lensa, antena, pita, sistem slot) | Sedang | 9 |
| J01–J06 | Journal & dokumen (kertas, kulit, stempel, polaroid, sticky note, Sector 7 tersensor) | Sedang | 9 |
| U01–U06 | Ikon & HUD (kunci, ✓ ditemukan, mute, cincin hotspot, lewati, titik hotspot) | Sedang | 2 & 4 |
| K01–K11 | Audio (ambient, UI, terminal, pintu, BGM) | Sedang | 9 |
| L01–L04 | Latar dunia 2045 (skyline, poster, ticker, kartu registri) | Sedang | 9 |
| M01–M06 | Toko (mockup merchandise, thumbnail digital, sampul Special Edition) | Sedang | 7 |
| N01–N04 | Galeri & proses (screenshot, concept art, sketsa WIP, teaser) | Rendah | 10 |
| P01–P07 | Model FBX untuk Unity | di luar cakupan web | — |

---

## E — Intro & efek layar

### E01 · Tampilan CCTV — 4 view
- **Dipakai di:** layar monitor dinding CCTV (Fase 4), fallback statis intro, kartu galeri.
- **Isi & teknis:** 4 gambar 16:9 — gang, lobi Command Center, koridor, depan Hideout. 1280×720, WebP ≤ 180 KB per gambar. Tanpa teks/timestamp (ditumpuk dari kode). Loop WebM 4 detik opsional.
- **Arah visual:** kamera diambil dari sudut tinggi seperti CCTV sungguhan, sedikit miring. Semua dingin. Hanya view depan Hideout yang punya satu lampu sodium — itu yang diklik menuju adegan pintu.
- **Selesai kalau:** keempatnya terasa dari dunia yang sama dengan diorama 3D A04/A07, dan masih terbaca saat ditampilkan di layar selebar 320 px.

### E02 · Overlay noise + timestamp
- **Dipakai di:** setiap feed CCTV, layar monitor, dan kartu "rekaman" di halaman proses.
- **Isi & teknis:** tiga lapisan terpisah — grain/noise (tile 256×256, opacity 0,06–0,10), timecode monospace `NVR-0741 // CAM 03 // 03:14:07`, dan indikator `● REC` yang berkedip. Utamakan dibuat prosedural di shader/CSS; PNG cadangan 1280×720.
- **Arah visual:** warna `kertas-berita` untuk teks, `rec` hanya untuk titik REC. Posisi: timecode kiri atas, REC kanan atas, nomor kamera kanan bawah.
- **Selesai kalau:** teks overlay tetap terbaca di atas gambar tergelap sekalipun, dan tidak menutupi bagian penting gambar.

### E03 · Efek glitch & transisi
- **Dipakai di:** perpindahan antar feed CCTV, transisi ke POV pintu, dan sesekali di layar "akses ditolak".
- **Isi & teknis:** satu efek, tiga intensitas — *ringan* (1–2 frame geser baris), *sedang* (geser warna RGB + 3 baris), *berat* (potong ke noise penuh, 150–250 ms). Implementasi: shader/CSS (`clip-path` + offset) atau 3–5 frame PNG.
- **Arah visual:** glitch hanya memakai warna yang sudah ada (biru-monitor, kertas-berita, rec). Jangan menambah ungu/hijau neon.
- **Selesai kalau:** durasi total ≤ 300 ms, tidak pernah lebih dari satu kali dalam 5 detik, dan mati total saat `prefers-reduced-motion`.

### E04 · Font monospace untuk CMD
- **Dipakai di:** boot CMD, log, kode NVR, nama berkas terminal.
- **Isi & teknis:** pilih **satu** keluarga monospace open-source, misalnya JetBrains Mono, IBM Plex Mono, atau Space Mono (ketiganya SIL OFL). Muat lewat `next/font`, catat lisensinya. Hanya untuk teks di dalam dunia — bukan untuk label kecil di antarmuka.
- **Arah visual:** berat regular cukup, ukuran 14–16 px di terminal, line-height 1,5. Warna `kertas-berita` di atas `malam-hujan`.
- **Selesai kalau:** karakter `0/O`, `1/l/I`, `{ }`, `//`, `>` mudah dibedakan, dan sudah dicatat di tabel lisensi.

### E05 · Tangan atau sosok meletakkan paket
- **Dipakai di:** adegan pintu (Fase 4), tepat sebelum paket muncul di lantai.
- **Isi & teknis:** siluet gelap, 3–5 keyframe PNG 1280×720 dengan alpha (atau video WebM 2–3 detik bila ingin bergerak halus). Alternatif: pakai model 3D B07.
- **Arah visual:** nyaris rata `malam-hujan`, tanpa detail wajah. Kalau memakai tepi cahaya, hanya hangat dari lampu sodium di sisi pintu — petunjuk bahwa sosok itu datang dari harapan, bukan ancaman.
- **Selesai kalau:** terbaca sebagai sosok manusia dalam ≤ 0,5 detik, dan tidak ada detail yang mengundang pertanyaan lore ("siapa dia?").

### E06 · Naskah teks boot CMD
- **Dipakai di:** layar boot (sekaligus progres muat asli), halaman 404 opsional.
- **Isi & teknis:** 8–12 baris teks pendek yang muncul bertahap, tiap baris 30–80 ms. Baris terakhir bertahan sampai aset selesai dimuat. Istilah hanya dari glosarium baku.
- **Contoh arah (boleh diubah, jangan mengarang lore baru):**
  ```text
  NVR-0741 // BOOT
  memuat kanal kamera ......... 4/4
  sinkron arsip kependudukan .. OK
  SECTOR 7 ................... DITOLAK
  menunggu operator ............
  ```
- **Arah visual:** monospace, satu warna, satu baris digarisbawahi atau berkedip sebagai kursor. Tidak ada progress bar berwarna.
- **Selesai kalau:** total durasi baca 4–8 detik, bisa dilewati, dan baris "SECTOR 7 — DITOLAK" tetap tampil walau boot gagal memuat 3D.

---

## F — Branding

### F01 · Logo & wordmark HEADHACKER
- **Dipakai di:** header situs, footer, OG image, layar loading, merchandise, kartu registri.
- **Isi & teknis:** SVG. Dua bentuk: **lockup horizontal** (ikon + wordmark) dan **ikon saja**. Versi warna: `kertas-berita` untuk latar gelap, `malam-hujan` untuk latar terang. Ruang kosong di sekitar logo minimal setinggi huruf H. Lebar minimum 120 px untuk lockup, 24 px untuk ikon.
- **Arah visual:** wordmark dari Archivo lebar ekstrem (bukan font baru). Ikon boleh berupa langkah sederhana dari topeng B05: satu lensa bulat di dalam bidang membulat dengan dua titik sekrup. Tanpa gradien, tanpa bayangan.
- **Selesai kalau:** ikon masih dikenali pada 24 px, versi satu warna tetap jelas, dan file tidak memuat font yang belum di-outline (jalankan *Outline Stroke* / *Object to Path* sebelum ekspor).

### F02 · Favicon
- **Dipakai di:** tab browser, bookmark, layar utama ponsel.
- **Isi & teknis:** `favicon.ico` 32×32 (16 juga), `icon-192.png` dan `icon-512.png` untuk manifest, `apple-touch-icon.png` 180×180. Semua diturunkan dari ikon F01.
- **Arah visual:** ikon saja tanpa wordmark. Latar `malam-hujan`, bidang ikon `kertas-berita`, satu aksen `biru-monitor` di lensa.
- **Selesai kalau:** masih terbaca di 16×16 (jangan menaruh detail sekrup pada versi ini).

### F03 · Gambar OG 1200×630
- **Dipakai di:** pratinjau tautan saat dibagikan (WhatsApp, X, Discord, LinkedIn).
- **Isi & teknis:** 1200×630 PNG/WebP ≤ 300 KB, satu gambar utama (bukan templat otomatis). Versi khusus untuk halaman Karakter dan Toko boleh menyusul.
- **Arah visual:** latar `malam-hujan`, judul besar Archivo di kiri (maksimal 6 kata), satu elemen visual di kanan (topeng atau monitor). Aman dari potongan: jaga teks di dalam 80% tengah.
- **Selesai kalau:** teks masih terbaca saat gambar ditampilkan 300 px lebar, dan tidak ada teks yang terpotong di berbagai rasio pratinjau.

### F04 · Layar loading
- **Dipakai di:** `Suspense` saat memuat 3D (Fase 4) dan perpindahan ke rute experience.
- **Isi & teknis:** komponen, bukan gambar: bidang `malam-hujan`, satu baris monospace (E04) dengan persentase muat asli, dan animasi garis pindai tipis. Durasi maksimal tampil 3 detik sebelum pesan "koneksi lambat" muncul.
- **Arah visual:** tenang, tanpa spinner berputar cepat. Kalau memakai titik REC berkedip, kedip 1 Hz.
- **Selesai kalau:** persentase berasal dari `useProgress`/loader sungguhan, dan versi tanpa animasi tetap menampilkan teks yang sama.

---

## G — Karakter 2D

### G01 · Concept sheet Head (depan, samping, belakang)
- **Dipakai di:** halaman Karakter, halaman Proses, Special Edition.
- **Isi & teknis:** satu lembar 3000×2000 PNG: tiga tampilan (depan, samping, belakang) dengan garis bantu tinggi yang sama, plus 2–3 sketsa ekspresi kecil. Kalau ada, sertakan versi siluet hitam-putih.
- **Arah visual:** harus konsisten dengan B05: cangkang `kertas-berita` gading, lensa hitam, pelat nomor logam. Garis tinta `#0C1418`, bayangan 2 pita (kertas-berita → `beton-basah`). Jangan memberi wajah manusia di balik topeng.
- **Selesai kalau:** ketiga tampilan bisa diletakkan berdampingan tanpa ada bagian yang berubah bentuk, dan warna sama dengan nilai di model 3D.

### G02 · Varian topeng (3)
- **Dipakai di:** Special Edition, halaman Karakter, fitur kustomisasi T01.
- **Isi & teknis:** 3 varian 1024×1024 PNG transparan: (1) utuh dengan nomor seri terbaca, (2) nomor seri dikerok, (3) satu sisi retak/tergores. Sudut dan pencahayaan identik antar varian.
- **Arah visual:** perubahan hanya di area yang diceritakan. Varian retak tidak menambah warna baru — cukup garis tinta dan bidang gelap.
- **Selesai kalau:** ketiganya bisa ditumpuk di posisi yang sama dan hanya bagian yang berubah yang bergeser (dipakai untuk efek "berubah" di Special Edition).

### G03 · Avatar Operator
- **Dipakai di:** halaman Karakter, balon pesan AI guide (opsional), halaman 404.
- **Isi & teknis:** 512×512 PNG transparan, ditambah 2 salinan dengan geser kanal merah/biru untuk efek glitch CSS. Lingkaran atau bidang membulat, wajah tidak pernah tampak — hanya garis-garis pemindaian atau bidang kosong.
- **Arah visual:** dominan `biru-monitor` di atas `malam-hujan`, satu garis `kertas-berita`. Jangan menyerupai wajah nyata atau maskot lucu.
- **Selesai kalau:** terbaca sebagai "orang di balik layar" tanpa menunjukkan identitas, dan tetap jelas di 64 px.

### G04 · Emblem Silent Watch
- **Dipakai di:** halaman Karakter, kartu glosarium, watermark halaman terkunci.
- **Isi & teknis:** SVG satu warna, bentuk simetris. Usul: iris diafragma kamera yang dibentuk dari 6 bilah, atau mata yang terbentuk dari lensa CCTV. Tanpa teks, atau dengan satu bentuk cincin.
- **Arah visual:** monokrom (`kertas-berita` atau `#0C1418`), garis 2 px setara. Terkesan resmi, dingin, seperti lambang lembaga — bukan lambang jahat.
- **Selesai kalau:** terbaca di 32 px dan tetap simetris tanpa perlu bayangan atau efek.

### G05 · Potret Killya tanpa topeng (opsional)
- **Dipakai di:** Special Edition dan halaman Karakter versi mendalam.
- **Isi & teknis:** 1 potret 1024×1280, tanpa latar ramai. Wajah setengah terang dari arah lampu sodium.
- **Arah visual:** jangan menyentuh latar belakang keluarga (masih berstatus konflik di dokumen konteks). Pakaian dan latar memakai `beton-basah`; hangat hanya di satu sisi wajah.
- **Selesai kalau:** tidak ada detail yang menetapkan lore yang belum diputuskan.

---

## T — Kustomisasi topeng (interaktif)

Ide fiturnya: pengunjung bisa mengganti lensa, antena, dan pita warna pada topeng, lalu melihat hasilnya. Karena itu semua part harus **satu kanvas, satu titik jangkar**, supaya bisa ditumpuk tanpa bergeser.

### T01 · Lensa (3 varian)
- **Dipakai di:** kustomisasi topeng, pelengkap halaman Karakter.
- **Isi & teknis:** 3 SVG/PNG 512×512 transparan: standar (kaca gelap), inframerah (cincin `rec` tipis di tepi lensa), retak (garis retak dari satu titik). Titik pusat lensa sama di ketiganya.
- **Arah visual:** kaca hampir hitam `#0C1418`, pantulan satu bentuk `biru-monitor` (bukan gradien). Retak hanya garis tinta 2 px.
- **Selesai kalau:** ditumpuk di atas G02 varian (1), ketiganya duduk di posisi yang sama tanpa celah.

### T02 · Antena (2 varian)
- **Dipakai di:** kustomisasi topeng.
- **Isi & teknis:** 2 siluet SVG: pendek tegak (1 batang), dan sayap pendek (2 batang miring). Menempel di sisi kanan atas cangkang; tinggi maksimal sama dengan 1/2 tinggi topeng.
- **Arah visual:** satu warna `beton-basah` dengan garis tinta; tidak lebih terang dari cangkang.
- **Selesai kalau:** tidak menutupi pelat nomor seri, dan tetap terbaca pada tampilan 256 px.

### T03 · Pita warna (3 varian)
- **Dipakai di:** kustomisasi topeng.
- **Isi & teknis:** 3 pita melintang di pelipis, SVG. Warna: `biru-monitor`, `beton-basah` lebih muda, dan `lampu-sodium`. Tidak ada warna keempat.
- **Arah visual:** pita hangat (sodium) hanya boleh tampil kalau pengunjung memilihnya — jangan jadi bawaan.
- **Selesai kalau:** warna pita tidak mengubah warna cangkang di sekitarnya.

### T04 · Sistem slot & jangkar (spesifikasi teknis, bukan gambar)
- **Dipakai di:** implementasi kustomisasi (Fase 9, opsional).
- **Isi & teknis:** satu kanvas SVG 1024×1024 dengan `viewBox="0 0 1024 1024"`. Koordinat jangkar ditulis di `config/mask.js`, misalnya `{ lens: { x: 512, y: 400, scale: 1 }, antenna: { x: 690, y: 250 }, band: { x: 512, y: 310 } }`. Semua part memakai viewBox yang sama sehingga tidak perlu perhitungan posisi di komponen.
- **Arah visual:** komponen kustomisasi memakai komponen UI netral; status terpilih memakai `biru-monitor`, bukan warna baru.
- **Selesai kalau:** mengganti tiga part sekaligus tidak menggeser satu pun, dan pilihan tersimpan di `localStorage` (dibungkus try/catch).

---

## J — Journal & dokumen

Semua aset di sini meniru benda fisik (kertas, kulit, tinta stempel) tetapi tetap digambar datar — bukan foto.

### J01 · Tekstur kertas
- **Dipakai di:** halaman Journal, kartu glosarium, latar Special Edition.
- **Isi & teknis:** tile seamless 512×512 PNG/WebP ≤ 80 KB, satu warna netral dengan variasi terang-gelap sangat halus. Dipakai sebagai overlay `opacity: 0.05–0.08` di atas `kertas-berita`.
- **Arah visual:** serat halus, tanpa noda besar atau lipatan yang mencolok. Tidak ada teks atau gambar di dalamnya.
- **Selesai kalau:** saat diulang 3×3 tidak terlihat sambungan, dan teks di atasnya tetap lolos kontras AA.

### J02 · Sampul kulit
- **Dipakai di:** sampul Journal (halaman utama Proses/Journal) dan kartu Special Edition.
- **Isi & teknis:** 1024×1536 (rasio 2:3) WebP. Kulit `beton-basah` gelap dengan garis jahitan di tepi, emblem F01 di tengah atas (emboss satu warna), dan satu pita penanda `biru-monitor`.
- **Arah visual:** tanpa kilap; "emboss" dibuat dengan dua garis tinta tipis, bukan bayangan blur.
- **Selesai kalau:** terlihat sebagai kulit buku pada 200 px, dan emblemnya tetap terbaca.

### J03 · Stempel CLASSIFIED / REDACTED
- **Dipakai di:** halaman Sector 7 terkunci, dokumen Special Edition, kartu glosarium `locked`.
- **Isi & teknis:** 2 SVG: `CLASSIFIED` (persegi panjang bertepi, huruf Archivo lebar, sedikit miring) dan `REDACTED` (tanpa bingkai). Tinta tidak rata: boleh memakai tekstur *mask* atau path yang sengaja tidak rapi. Ukuran dasar 320×120.
- **Arah visual:** tinta `#0C1418` untuk pemakaian umum; versi `rec` hanya untuk stempel `CLASSIFIED` di halaman yang benar-benar menolak akses (Sector 7). Ini satu-satunya tempat merah di Journal.
- **Selesai kalau:** stempel tetap terbaca di atas kertas dan tidak menutupi judul halaman.

### J04 · Foto polaroid (3)
- **Dipakai di:** halaman Journal, Special Edition, halaman Proses.
- **Isi & teknis:** 3 gambar 640×640 WebP: (1) meja dengan satu lampu hangat — "satu hal indah", (2) sudut Hideout, (3) atap kota malam. Bingkai putih polaroid dibuat dengan CSS, bukan bagian gambar. Satu foto boleh sobek di satu sisi (mask).
- **Arah visual:** foto pertama satu-satunya yang dominan hangat; dua lainnya dingin. Tidak ada wajah orang yang bisa dikenali.
- **Selesai kalau:** ketiganya terasa diambil dengan kamera yang sama (grain, kontras, suhu warna seragam).

### J05 · Sticky note
- **Dipakai di:** halaman Journal, catatan devlog, petunjuk di Special Edition.
- **Isi & teknis:** satu bentuk SVG 256×256 (kotak dengan satu sudut terlipat). Warna dasar `kertas-berita` dengan satu varian lebih gelap; tulisan di atasnya memakai Public Sans — **jangan** menambah font tulisan tangan.
- **Arah visual:** miring 2–3 derajat saat dipakai, satu pin atau selotip kecil. Maksimal 2 sticky note terlihat sekaligus di satu layar.
- **Selesai kalau:** teks di atasnya tetap lolos kontras dan note tidak dipakai sebagai tombol.

### J06 · Halaman Sector 7 tersensor
- **Dipakai di:** glosarium (istilah `locked`), halaman Journal.
- **Isi & teknis:** satu komposisi SVG/PNG 1200×1600: judul "SECTOR 7", blok blok hitam penyensor (bukan teks asli yang diburamkan), stempel `CLASSIFIED`, watermark emblem Silent Watch. Berkas tidak boleh memuat isi asli — sensor dilakukan dengan bidang, bukan blur.
- **Arah visual:** blok sensor `#0C1418` di atas kertas `kertas-berita`; semua teks lain netral. Tidak ada detail lore baru.
- **Selesai kalau:** tidak ada satu kata pun dari konten asli yang bisa dipulihkan dari file (karena memang tidak ditulis).

---

## U — UI & HUD

Semua ikon satu keluarga: kanvas 24×24, `stroke-width` 2, ujung bulat, satu warna `currentColor` supaya mengikuti token teks. Boleh memakai keluarga open-source (mis. Lucide, ISC) lalu disesuaikan — jangan mencampur dua keluarga.

### U01 · Ikon terkunci
- **Dipakai di:** glosarium `locked`, kartu Special Edition yang belum dimiliki.
- **Isi & teknis:** SVG 24×24, gembok dengan lubang kunci. Dilengkapi `aria-label="Terkunci"`.
- **Arah visual:** `currentColor`; di halaman Sector 7 boleh diberi titik `rec` 4 px di sudut.
- **Selesai kalau:** terbaca di 16 px dan bukan satu-satunya penanda status (selalu ada teks "Terkunci").

### U02 · Ikon terbuka
- **Dipakai di:** pasangan U01 — item yang sudah dimiliki/dibuka.
- **Isi & teknis:** SVG 24×24, gembok terbuka (batang terangkat).
- **Arah visual:** kalau perlu status sukses, gunakan `biru-monitor`; jangan pakai hijau (tidak ada token hijau).
- **Selesai kalau:** bentuknya pencerminan akurat dari U01 (ketebalan sama).

### U03 · Ikon ✓ ditemukan
- **Dipakai di:** HUD discovery (hotspot yang sudah dikunjungi), daftar glosarium.
- **Isi & teknis:** SVG 24×24, centang di dalam lingkaran tipis.
- **Arah visual:** `currentColor`; status "baru ditemukan" memakai `lampu-sodium` sesaat lalu kembali netral.
- **Selesai kalau:** tidak pernah dipakai sebagai satu-satunya informasi ("2/6 ditemukan" tetap ditulis).

### U04 · Ikon mute / unmute
- **Dipakai di:** tombol audio global (selalu terlihat bila audio aktif).
- **Isi & teknis:** dua SVG 24×24: pengeras suara dengan gelombang, dan pengeras suara dengan garis miring.
- **Arah visual:** `currentColor`; status bisu boleh memakai `kertas-berita` redup, bukan merah.
- **Selesai kalau:** status bisa dibedakan tanpa melihat warna (bentuk gelombang hilang).

### U05 · Cincin hotspot
- **Dipakai di:** titik yang bisa diklik di adegan 3D (pintu, paket, monitor, topeng).
- **Isi & teknis:** SVG 48×48: dua lingkaran konsentris; animasi denyut via CSS (skala 1 → 1,3, opacity 0,6 → 0) 1,8 detik. Varian hover: cincin lebih terang dan label teks.
- **Arah visual:** cincin `biru-monitor`, isi titik `kertas-berita`. Jangan lebih dari 3 hotspot menyala bersamaan.
- **Selesai kalau:** berhenti berdenyut saat `prefers-reduced-motion`, dan tetap terlihat di atas latar gelap.

### U06 · Ikon lewati intro
- **Dipakai di:** tombol "Lewati intro" (selalu terlihat sejak detik pertama).
- **Isi & teknis:** SVG 24×24, segitiga ganda ke kanan atau garis lewat, disertai teks "Lewati intro".
- **Arah visual:** tombol netral `beton-basah` dengan teks `kertas-berita`; jangan memakai warna hangat.
- **Selesai kalau:** kontras teks AA, area klik minimal 44×44 px, dan fokus keyboard terlihat.

---

## K — Audio

Semua audio mulai **setelah interaksi pengguna**, dengan tombol bisukan global. Level relatif: SFX 0,4 · ambient 0,25 · BGM 0,2. Format utama OGG/Opus; WAV hanya untuk SFX pendek. Semua loop harus mulus (titik awal dan akhir di zero-crossing, tanpa klik).

| Kode | Nama | Fungsi | Durasi & teknis | Catatan visual/suasana |
|---|---|---|---|---|
| K01 | Ambient hujan | Latar utama situs | Loop 30–60 dtk, stereo, OGG ≤ 1,2 MB | Hujan ringan di kejauhan, bukan badai. Boleh berlapis, tanpa ritme |
| K02 | Ambient kota malam | Latar halaman dalam kota / gang | Loop 40–60 dtk, OGG ≤ 1 MB | Jauh: dengung lalu lintas, sesekali sirine samar. Jangan bertabrakan dengan K01 — pilih salah satu per halaman |
| K03 | Dengung CRT | Layar monitor, boot, bagian monitor | Loop 4–6 dtk, OGG/WAV ≤ 200 KB | Nada rendah 50–60 Hz tipis dengan sedikit desis listrik. Boleh juga dibuat dengan Web Audio, bukan berkas |
| K04 | Klik UI | Semua tombol utama | 40–80 ms, WAV ≤ 30 KB | Pendek, kering, tanpa gema. Volume terdengar jelas tapi tidak keras |
| K05 | Hover UI | Hanya elemen yang benar-benar interaktif | 20–50 ms, WAV ≤ 20 KB | Lebih pelan dari K04, lebih tinggi sedikit. Jangan dipasang di semua kartu |
| K06 | Chime discovery | Saat hotspot baru ditemukan / istilah terbuka | 400–700 ms, WAV ≤ 80 KB | Dua nada naik, hangat (mirip K03 nada tinggi). Satu-satunya SFX yang boleh terasa "enak didengar" |
| K07 | Balik halaman | Journal, glosarium, Special Edition | 250–400 ms, WAV ≤ 80 KB | Kertas digesek, bukan suara digital |
| K08 | Ketikan terminal | Boot CMD | Loop 1–2 dtk atau per huruf, WAV ≤ 60 KB | Ketukan tombol mekanik pelan; boleh dihasilkan Web Audio dengan noise pendek |
| K09 | Pintu berderit | Adegan pintu / `door_open` | 800–1200 ms, WAV ≤ 150 KB | Logam tua, satu nada turun, tanpa teriakan/jumpscare |
| K10 | BGM loop | Halaman utama (canvas), Special Edition | Loop 60–90 dtk, OGG ≤ 1,5 MB | Gelap tapi ada harapan: satu motif piano/sintesis hangat di atas pad dingin. Tidak boleh berisik dan harus meredup saat dialog/UI dibuka |
| K11 | Bunyi paket | Saat paket dibuka (`package_open`) | 500–800 ms, WAV ≤ 100 KB | Lakban terbuka, kardus, lalu satu denting kecil logam saat topeng terlihat |

**Selesai kalau (berlaku untuk semua):** tidak ada klik di ujung loop, level puncak tidak clipping (SFX puncak ≤ −3 dBFS), dan nama + sumber + lisensi tercatat di tabel bawah.

---

## L — Latar dunia 2045

Dipakai di halaman Proses, Glosarium, Special Edition, dan sebagai latar jendela Hideout (C04). Semuanya adalah **teks dan gambar di dalam dunia** — jadi boleh memakai gaya yang lebih "resmi/arsip", bukan gaya antarmuka.

### L01 · Skyline kota — kontras kaya dan miskin
- **Dipakai di:** latar jendela Hideout, sampul Special Edition, halaman Proses.
- **Isi & teknis:** 3840×1600 WebP ≤ 400 KB, dibagi 3 lapisan terpisah (PNG transparan): jauh (siluet menara), sedang (gedung kaya, terang), dekat (blok miskin, gelap, kabel, tandon). Boleh 2560×1080 kalau ukuran terlalu besar.
- **Arah visual:** kontras diceritakan lewat **kerapatan dan cahaya**, bukan warna baru: sisi kaya memakai `biru-monitor` dan `kertas-berita`, sisi miskin `malam-hujan` dengan sedikit sodium. Tidak ada bendera, lambang negara, atau nama lembaga nyata.
- **Selesai kalau:** ketiga lapisan bisa disusun tanpa celah, dan batas kaya/miskin terlihat tanpa penjelasan.

### L02 · Poster satir "Indonesia Emas"
- **Dipakai di:** halaman Proses, Journal, Special Edition.
- **Isi & teknis:** 1024×1536 WebP, gaya poster cetak datar: judul besar Archivo, satu ilustrasi siluet, 2–3 baris slogan, logo fiktif. Teks fiktif, bukan kutipan nyata.
- **Arah visual:** palet terbatas `kertas-berita`, `biru-monitor`, `lampu-sodium`, `beton-basah`. Nuansa satir datang dari kontras antara slogan dan gambar (pabrik di balik pagar, antrean, kamera). Hindari simbol partai, pejabat, atau lembaga nyata.
- **Selesai kalau:** terbaca sebagai poster dalam dunia game, bukan poster kampanye nyata, dan tidak memuat nama orang sungguhan.

### L03 · Ticker berita
- **Dipakai di:** halaman Proses, kutipan berita di Journal, layar monitor pada diorama.
- **Isi & teknis:** komponen dengan 6–8 headline pendek (≤ 70 karakter) + label `BERITA MALAM · 2045`. Boleh SVG/HTML strip; animasi bergulir 30–40 detik, berhenti saat `prefers-reduced-motion`.
- **Arah visual:** latar `malam-hujan`, teks `kertas-berita`, penanda `BERITA` memakai `lampu-sodium` tipis. Satu warna aksen saja.
- **Selesai kalau:** teks tidak terpotong di 375 px (ticker melambat/membungkus, bukan terpotong), dan isinya konsisten dengan lore (tidak menyebut angka atau peristiwa yang belum ada di glosarium).

### L04 · Kartu registri NVR-0741
- **Dipakai di:** halaman Proses, Special Edition, petunjuk identitas Operator.
- **Isi & teknis:** 1024×648 WebP (rasio kartu ID), berisi: nomor `NVR-0741`, foto siluet (boleh G03 versi kecil), chip, barcode palsu (bukan barcode sungguhan yang memuat data), tanggal terbit fiktif.
- **Arah visual:** latar `kertas-berita` kusam, garis tinta, satu pita `biru-monitor`. **Jangan** menulis arti NVR-0741 atau nama asli pemilik.
- **Selesai kalau:** semua kolom terisi kecuali yang memang disensor, dan tidak ada informasi yang melanggar aturan lore bagian 12.

### L05 · Kliping berita koran (opsional)
- **Dipakai di:** Journal, Special Edition.
- **Isi & teknis:** 1 halaman koran fiktif 1200×1600 dengan judul utama, kolom teks, dan satu foto (boleh L01 versi kecil). Teks dummy yang tetap masuk akal, bukan lorem.
- **Arah visual:** hitam-putih kertas-berita; foto ber-grain.
- **Selesai kalau:** bisa dibaca judulnya saja dan tidak bertentangan dengan kronologi lore.

---

## M — Toko

Semua gambar produk 1:1, latar `malam-hujan` (atau `beton-basah`), produk memenuhi sekitar 80% bingkai. Nama dan harga akan ditampilkan oleh antarmuka — **jangan menaruh teks harga/judul di dalam gambar**.

### M01 · Mockup kaos
- **Dipakai di:** kartu produk dan halaman detail produk kategori fisik.
- **Isi & teknis:** 1200×1200 WebP ≤ 150 KB. Kaos warna `beton-basah` gelap dengan wordmark F01 kecil di dada kiri, ditampilkan di bidang datar (lipat sederhana boleh).
- **Arah visual:** ilustrasi datar, garis tinta; tanpa orang/model.
- **Selesai kalau:** produk terbaca sebagai kaos pada 200 px dan warnanya tidak bertabrakan dengan latar kartu.

### M02 · Mockup poster
- **Dipakai di:** kartu & detail produk poster.
- **Isi & teknis:** 1200×1200 WebP. Poster A3 memakai olahan L01 atau L02, dipasang di dinding `beton-basah` dengan satu pin.
- **Arah visual:** poster harus jadi titik terang — bingkai gelap, poster terang.
- **Selesai kalau:** tepi kertas terlihat dan tidak ada teks yang terpotong.

### M03 · Mockup stiker
- **Dipakai di:** kartu & detail produk stiker.
- **Isi & teknis:** 1200×1200 WebP. Lembar stiker berisi 4–5 potongan: emblem Silent Watch (G04), ikon topeng, wordmark, tulisan "Every shortcut has a price", satu noda tinta.
- **Arah visual:** potongan di atas bidang `kertas-berita` dengan garis potong putus-putus.
- **Selesai kalau:** setiap stiker terbaca di 64 px.

### M04 · Thumbnail item digital — Wallpaper pack
- **Dipakai di:** toko kategori non-fisik, perpustakaan.
- **Isi & teknis:** 1200×1200 WebP. Kisi 2×2 berisi 4 pratinjau wallpaper (turunan L01, E01, J04) dengan label "4 file · 3840×2160" sebagai bagian gambar? — **tidak**, label ditulis oleh UI; cukup kisi gambarnya.
- **Arah visual:** empat gambar harus terlihat berbeda suasana tetapi satu palet.
- **Selesai kalau:** gambar thumbnail tetap jelas saat dipotong 1:1 di kartu produk.

### M05 · Thumbnail item digital — Art pack
- **Dipakai di:** toko kategori non-fisik, perpustakaan.
- **Isi & teknis:** 1200×1200 WebP. Tumpukan 3–4 lembar concept art (G01, L02, N02) sedikit miring, seperti berkas di atas meja.
- **Arah visual:** satu lembar teratas harus paling terbaca; gunakan kertas-berita sebagai latar meja/kertas.
- **Selesai kalau:** tidak terlihat seperti lolos dari UI (tidak ada bingkai kartu di dalam gambar).

### M06 · Sampul Special Edition
- **Dipakai di:** halaman Dukung, kartu produk Special Edition, perpustakaan.
- **Isi & teknis:** 1200×1600 (3:4) WebP. Komposisi: topeng B05/G02 di kanan, judul "SPECIAL EDITION" (UI yang menulis, gambar cukup ruang kosong di kiri), segel lilin atau pita `lampu-sodium`.
- **Arah visual:** satu-satunya produk yang boleh dominan hangat, karena ini "harapan" yang dibeli untuk mendukung pengembang.
- **Selesai kalau:** terlihat berharga dibanding produk lain tanpa memakai gradien atau efek kilau.

---

## N — Galeri & Proses

### N01 · Screenshot gameplay (minimal 4)
- **Dipakai di:** halaman Galeri, OG halaman tertentu, lampiran laporan.
- **Isi & teknis:** 1920×1080, WebP q85 ≤ 250 KB. Ambil dari build game terbaru: satu suasana kota, satu momen hacking, satu interior Hideout, satu tampilan UI game.
- **Arah visual:** jangan memberi filter berat; kalau ada HUD game, biarkan terlihat. Semua screenshot harus dari versi yang sama (tidak mencampur build lama).
- **Selesai kalau:** keempatnya tidak buram dan tidak ada bagian UI yang terpotong di tepi.

### N02 · Concept art (minimal 3)
- **Dipakai di:** halaman Galeri, Special Edition.
- **Isi & teknis:** 1600×900 atau 1080×1350, WebP ≤ 300 KB: (1) suasana kota 2045, (2) interior Hideout, (3) Head di bawah lampu. Boleh berupa sketsa berwarna datar.
- **Arah visual:** tetap mengikuti palet token; beri catatan singkat di sisi gambar (keterangan proses) bila memungkinkan.
- **Selesai kalau:** bisa dibuka di lightbox tanpa terlihat pecah di layar 1440 px.

### N03 · Sketsa & render WIP
- **Dipakai di:** halaman Proses (devlog), laporan bab implementasi.
- **Isi & teknis:** 4–8 gambar, bebas rasio, WebP ≤ 200 KB. Tangkapan viewport Blender, wireframe, atau coretan awal sebelum final.
- **Arah visual:** apa adanya; ini justru bagian yang bagus untuk laporan karena memperlihatkan proses.
- **Selesai kalau:** setiap gambar punya keterangan satu baris (tanggal, aset apa, tahap apa).

### N04 · Video teaser pendek (opsional)
- **Dipakai di:** fallback mobile untuk halaman depan, kartu berbagi.
- **Isi & teknis:** 15–30 detik, 1280×720, WebM/MP4 ≤ 3 MB, tanpa suara atau dengan BGM K10.
- **Arah visual:** potongan dari intro: boot → CCTV → pintu → paket → topeng. Tanpa tulisan besar.
- **Selesai kalau:** bisa diputar di ponsel tanpa buffering dan poster-nya memakai gambar dari E01.

---

## P — Model FBX untuk Unity (di luar cakupan web)

Ini bukan pekerjaan PKL web — dicatat supaya model web tidak dibuat bertentangan dengannya. Model web diekspor **GLB**, model Unity memakai **FBX**; keduanya bisa berasal dari berkas Blender yang sama.

| Kode | Aset | Catatan untuk versi web |
|---|---|---|
| P01 | Safehouse / Hideout modular | Bisa memakai ulang C01–C05; jangan membuat dua desain berbeda |
| P02 | Pintu beranimasi | Sumber sama dengan B01 (`door_open`) |
| P03 | CCTV dengan cone pandang | Cone pandang dibuat di Unity/shader, bukan mesh di web |
| P04 | RFID reader & kartu | Bisa jadi aset 3D web tambahan bila waktu (kategori D) |
| P05 | Keypad | Sama seperti P04 |
| P06 | USB & tablet | Perbandingan dengan D01–D02 (equipment yang sudah ada) |
| P07 | Meja kantor Command Center | Boleh dipakai sebagai diorama A05 versi lebih detail bila perlu |

**Aturan:** nama berkas tetap `hh_<kategori>_<nama>_v01`; satu aset satu sumber Blender; kalau model web dan Unity berbeda, catat di `docs/KEPUTUSAN.md`.

---

## Tabel lisensi (isi saat aset pihak ketiga dipakai)

| Aset | Jenis | Sumber / pembuat | Lisensi | Atribusi wajib? | Dipakai di |
|---|---|---|---|---|---|
| E04 font monospace | Font | (isi: JetBrains Mono / IBM Plex Mono / Space Mono) | SIL OFL 1.1 | Tidak wajib di UI, wajib sertakan file lisensi | Terminal, boot CMD |
| (ikon UI) | Ikon | (isi: mis. Lucide) | ISC | Sertakan catatan lisensi | U01–U06 |
| K01–K11 | Audio | (isi: mis. Kenney, Freesound) | (CC0 / CC-BY 4.0) | Kalau CC-BY: tulis nama pembuat | Ambient, SFX, BGM |
| Archivo, Public Sans | Font | Google Fonts | SIL OFL 1.1 | Sertakan file lisensi | Seluruh situs |

**Aturan:** kalau sumber tidak jelas lisensinya, jangan dipakai. Untuk audio CC-BY, atribusi ditulis di footer atau halaman kredit.

---

## Pemetaan ke fase kerja

| Fase | Aset yang dikerjakan | Catatan |
|---|---|---|
| 2 (desain & halaman) | F01–F03, G01–G04, U01–U06 | Logo dan ikon dibutuhkan sebelum halaman jadi; concept art boleh menyusul dengan placeholder bertanda |
| 3 (aset 3D) | — | Aset di dokumen ini tidak menghalangi 3D; E01 bisa dibuat dari render diorama nanti |
| 4 (intro) | E01–E06, F04 | E01 bisa berupa render diorama A04/A07, jadi kerjakan setelah 3D setidaknya satu view jadi |
| 7 (toko) | M01–M06 | Mockup bisa dibuat dari F01/G04/L01/L02 yang sudah ada |
| 9 (pelengkap) | T01–T04, J01–J06, K01–K11, L01–L05 | Semua prioritas Sedang — potong dari yang paling bawah bila waktu habis |
| 10 (uji & sidang) | N01–N04 | Kumpulkan screenshot dari build final, bukan dari prototipe lama |

**Urutan praktis kalau kamu mulai dari nol hari ini:** F01 (logo) → F02 → U01–U06 → F03 → E04 (font) → E02/E03 → G01–G04 → E06 → F04 → lalu berhenti dan lanjut 3D. Sisanya (J, K, L, M, T) menyusul di fase 9–7.
