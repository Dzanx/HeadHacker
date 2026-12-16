# Struktur Folder — HeadHacker Web

Peta singkat: folder apa, isinya apa, kapan diisi, dan contoh nama berkasnya.
Rujukan: bagian 5.2 dokumen konteks, task 1.4–1.6 di `ROADMAP-TODO.md`.

## Pohon folder

```text
headhacker-web/
├─ app/                      ← hanya rute dan kerangka halaman (App Router)
│  ├─ (site)/                ← halaman biasa: game, karakter, galeri, proses, dukung, toko, akun
│  ├─ (experience)/          ← intro dan adegan 3D
│  ├─ admin/                 ← panel admin
│  ├─ api/                   ← route handler: checkout, midtrans/notify, guide
│  ├─ fonts/                 ← font lokal (Geist dari scaffold)
│  ├─ layout.js              ← kerangka HTML akar
│  └─ globals.css            ← Tailwind + token warna
├─ components/
│  ├─ ui/                    ← tombol, kartu, badge, dialog (tanpa 3D)
│  └─ three/                 ← scene, model, shader, kanvas R3F
├─ config/                   ← angka dan pilihan yang bisa berubah (bukan teks konten)
├─ content/                  ← naskah/konten: glossarium, karakter, devlog
├─ lib/                      ← kode penghubung ke Supabase, Midtrans, auth, util
├─ scripts/                  ← skrip sekali jalan (optimasi aset, hitung progres)
├─ public/                   ← hanya aset kecil
├─ docs/                     ← catatan proyek + bukti
└─ tools/                    ← generator aset (sudah kamu punya)
```

## Kenapa `(site)` dan `(experience)` pakai kurung?

Folder di dalam `app/` **menjadi bagian URL**. Karena itu:

| Folder | URL yang dihasilkan | Perlu kurung? |
|---|---|---|
| `app/(site)/page.js` | `/` | Ya. Kurung = *route group*, namanya tidak masuk URL, tapi boleh punya `layout.js` sendiri |
| `app/(experience)/intro/page.js` | `/intro` | Ya, sama |
| `app/admin/page.js` | `/admin` | Tidak, memang ingin muncul di URL |
| `app/api/checkout/route.js` | `/api/checkout` | Tidak |

Tanpa kurung, `app/site/page.js` menjadi `/site` — halaman duplikat yang tidak diminta. Dua route group juga boleh sama-sama punya `layout.js`, jadi `(site)` bisa memakai header/footer biasa sementara `(experience)` memakai kanvas penuh tanpa header.

## Isi tiap folder

### `app/` — rute saja
Aturan praktis: **di dalam `app/` hanya ada `page.js`, `layout.js`, `loading.js`, `error.js`, `route.js`** dan folder rute. Komponen yang dipakai ulang tidak boleh ditaruh di sini — itu sebabnya `components/` dipindah ke root.

| Rencana berkas | Dibuat di task |
|---|---|
| `app/(site)/page.js` | 2.2 (halaman depan) |
| `app/(site)/game/page.js`, `karakter/`, `galeri/`, `proses/`, `dukung/`, `toko/`, `akun/` | Fase 2, 7 |
| `app/(experience)/intro/page.js` | Fase 4 |
| `app/admin/layout.js`, `app/admin/page.js` | Fase 8 |
| `app/api/checkout/route.js`, `app/api/midtrans/notify/route.js` | Fase 6 |

### `components/ui/` dan `components/three/`
- `ui/`: komponen yang bisa dipakai di mana saja dan **tidak menyentuh 3D**. Contoh: `Button.jsx`, `Badge.jsx`, `Card.jsx`, `SectionTitle.jsx`, `Hotspot.jsx` (cincin HTML/SVG di atas kanvas).
- `three/`: semua yang mengandung three.js/R3F. **Wajib `"use client"`** di baris pertama dan tidak boleh diimpor ke halaman non-3D. Contoh: `CanvasRoot.jsx`, `ToonMaterial.jsx`, `MaskScreen.jsx`, `CrtOverlay.jsx`, `scene/Intro.jsx`.

### `config/` — angka, tautan, pilihan
Gunanya: satu tempat untuk hal yang **bisa berubah tanpa mengubah tampilan**. Komponen membaca dari sini, tidak menulis nilai langsung.

| Berkas | Isi | Task |
|---|---|---|
| `config/site.js` | `name`, `tagline`, `releaseDate` (atau `null` bila belum diputuskan — lihat KEPUTUSAN B02), `links`, `features: { shop, donation, specialEdition, aiGuide }` | 1.5, 9.1 |
| `config/assets.js` | daftar nama/URL GLB nanti (masih kosong di Fase 1) | 1.6, 3.17 |
| `config/mask.js` | koordinat slot kustomisasi topeng (T04) | 9 (opsional) |
| `config/products.js` | *tidak perlu* — produk dibaca dari tabel `products` Supabase | — |

Contoh bentuk `config/site.js` yang aman sekarang:

```js
export const site = {
  name: "HeadHacker",
  tagline: "Setiap jalan pintas ada harganya.",
  releaseDate: null, // isi saat tanggal rilis diputuskan (KEPUTUSAN B02)
  links: {},
  features: { shop: false, donation: false, specialEdition: false, aiGuide: false },
};
```

### `content/` — naskah
Teks yang ditampilkan ke pengunjung, dipisah dari komponen supaya bisa diedit tanpa menyentuh kode.

| Rencana berkas | Isi | Task |
|---|---|---|
| `content/glossary.json` | istilah + definisi + `visibility` (`public`/`locked`) | Fase 2 / 5 |
| `content/characters.json` | data halaman Karakter | Fase 2 |
| `content/devlog/*.md` atau `.mdx` | catatan devlog | Fase 9 |
| `content/faq.json` | pertanyaan umum halaman Dukung | Fase 2 |

Benturan yang perlu dijaga: setelah Supabase dipakai (Fase 5), glosarium dan devlog **pindah ke tabel** `glossary_terms` dan `devlog_posts`. `content/` lalu hanya untuk teks statis yang tidak butuh database. Jangan menulis isi glossarium di dua tempat.

### `lib/` — kode penghubung
Semua yang berbicara dengan dunia luar atau dipakai banyak komponen.

| Rencana berkas | Isi | Sisi | Task |
|---|---|---|---|
| `lib/supabase.js` | klien Supabase untuk browser (public key) | klien | 5.x |
| `lib/supabase-server.js` | klien Supabase untuk server dengan cookie `@supabase/ssr` | server | 5.x |
| `lib/supabase-admin.js` | klien service role — **hanya server**, jangan pernah diimpor komponen `"use client"` | server | 6.x |
| `lib/midtrans.js` | panggilan Snap dari server | server | 6.2 |
| `lib/auth.js` | `getUser()`, `requireAdmin()` | server | 8.x |
| `lib/schemas.js` | skema zod: `checkoutSchema`, `donationSchema` | keduanya | 6.1 |
| `lib/format.js` | `formatIDR()`, `formatDate()` | keduanya | Fase 2 |
| `lib/rate-limit.js` | pembatas laju sederhana | server | 6.x |

Aturan pemisahan: berkas yang memakai kunci rahasia **tidak boleh** punya `"use client"` dan tidak boleh diimpor dari komponen. Kalau tidak yakin, taruh di `lib/server/`.

### `scripts/` — perkakas, bukan bagian aplikasi
Dijalankan dengan `node scripts/nama.mjs`; tidak ikut dikirim ke browser.

| Rencana berkas | Gunanya | Task |
|---|---|---|
| `progress.mjs` | menghitung checkbox `docs/ROADMAP-TODO.md`, memperbarui tabel persentase | sudah ada (pindahkan dari folder lama) |
| `optimize-glb.mjs` | kompres GLB (Draco/Meshopt) | 3.x |
| `generate-manifest.mjs` | menulis `public/headhacker/_manifest.json` dari daftar aset | Fase 9 |

## Catatan: ukuran `public/` saat ini

Per 15 Des 2026: **15,8 MB dalam 69 berkas**, dan 13,8 MB di antaranya tiga berkas WAV di `public/headhacker/audio/` — `amb_hujan` 5,0 MB, `bgm_loop` 5,0 MB, `amb_kota` 3,4 MB.

Ini belum mendesak, tapi dua hal menyusul:

1. Spesifikasi audio (K01–K11) meminta format **OGG/Opus**; WAV hanya untuk SFX pendek. Tiga berkas besar itu kandidat pertama dikonversi — 5 MB bisa menjadi sekitar 0,3–0,6 MB.
2. Aturan bagian 5.5: `public/` hanya untuk aset kecil, sisanya ke storage terpisah. Lakukan sebelum deploy (1.10) bila totalnya membengkak; cara mengukur:

```powershell
Get-ChildItem public -Recurse -File | Measure-Object Length -Sum | ForEach-Object { "{0:N1} MB dalam {1} berkas" -f ($_.Sum/1MB), $_.Count }
```
