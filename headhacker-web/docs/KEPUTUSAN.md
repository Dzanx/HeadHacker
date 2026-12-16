# Keputusan Teknis — HeadHacker Web

> Lampiran laporan PKL. Setiap keputusan teknis penting dicatat: tanggal, pilihan, dan alasan satu baris.
> Gunanya supaya pertanyaan "kenapa memilih ini, bukan itu?" di sidang bisa dijawab dengan catatan, bukan ingatan.
>
> Aturan: kalau keputusan berubah, jangan hapus baris lama — tambah baris baru, lalu tandai yang lama sebagai *digantikan*.

Terakhir diperbarui: 15 Desember 2026 · Pemilik: Dzaha

---

## 1. Keputusan yang sudah diambil

| # | Tanggal | Keputusan | Alternatif yang ditolak | Alasan |
|---|---|---|---|---|
| K01 | 15 Des 2026 | Repo baru `headhacker-web`, tidak melanjutkan repo lama | Melanjutkan repo lama (`headhacker.vercel.app`) | Repo lama membawa ±6 GB aset di `public/models` dan adegan yang akan dibongkar; mulai dari kerangka baru lebih bersih dan sesuai struktur dokumen konteks |
| K02 | 15 Des 2026 | Next.js 14.2.35 dengan App Router | Pages Router; Next 15/16 | App Router memberi SSR untuk SEO dan Route Handler untuk API pembayaran dalam satu proyek; Next 15+ menuntut React 19 |
| K03 | 15 Des 2026 | React dikunci di 18 (`"react": "^18"`, terpasang 18.3.1) | React 19 | `@react-three/fiber` 8 belum kompatibel dengan React 19; memaksa React 19 berarti tidak ada 3D sama sekali |
| K04 | 15 Des 2026 | `three` dikunci `~0.160.1` | `^0.160.1` | three.js masih di bawah 1.0: `^` mengizinkan lompat ke 0.161+ yang bisa mengubah API, `~` hanya mengizinkan patch 0.160.x |
| K05 | 15 Des 2026 | Stack 3D: `three` 0.160.1 + `@react-three/fiber` 8.18.0 + `@react-three/drei` 9.122.0 | three.js murni tanpa R3F | three = mesin 3D; R3F = penerjemah ke gaya React supaya tersambung dengan state; drei = komponen siap pakai (pemuatan GLB, instancing) |
| K06 | 15 Des 2026 | State pengalaman memakai zustand 5.1.0 | Redux; React Context berlapis | Ringan, tanpa provider; cukup untuk state urutan intro (`boot → cctv → door → package → reveal → done`) |
| K07 | 15 Des 2026 | Validasi input memakai zod 4.6.7 di batas API | Validasi manual dengan `if` | Data dari klien tidak dipercaya; bentuk `{ items }` dan `{ donation }` harus eksplisit. Catatan: zod versi 4, galat dibaca dari `.issues` |
| K08 | 15 Des 2026 | Data & akun memakai Supabase (`@supabase/supabase-js` 2.120.0 + `@supabase/ssr` 0.12.7) | Backend buatan sendiri | Database, auth, storage, dan Row Level Security dalam satu layanan |
| K09 | 15 Des 2026 | Build pertama sukses: rute `/` 92.6 kB First Load JS, `/_not-found` 88.1 kB | — | Angka dasar (baseline) sebelum fitur ditambahkan; target akhir halaman non-3D < ~200 kB gzip |
| K11 | 15 Des 2026 | **JavaScript/JSX** (scaffold ulang tanpa TypeScript: ada `jsconfig.json`, `app/layout.js`, `app/page.js`) | TypeScript | Sesuai dokumen konteks bagian 5.2; scaffold TypeScript sebelumnya dibuang sebelum ada kode fitur |
| K10 | 15 Des 2026 | `npm audit --omit=dev` melaporkan 2 temuan pada postcss 8.4.31 bawaan Next 14.2.35 — dibiarkan, dicatat | `npm audit fix --force` (memasang next@16.5.1) | Perbaikan menuntut Next 16 + React 19, mematahkan R3F 8. Risiko diterima: CSS sepenuhnya ditulis pengembang, tidak ada CSS dari pengguna yang masuk pipeline build. Ditinjau ulang saat upgrade Next |

---

## 2. Belum diputuskan

Diisi saat fasenya tiba. Jangan dikosongkan diam-diam — kalau sudah diputuskan, pindahkan ke tabel bagian 1 sebagai baris baru.

| # | Hal | Fase | Status | Catatan |
|---|---|---|---|---|
| ~~B01~~ | Bahasa: JavaScript/JSX atau TypeScript | sebelum 1.4 | **selesai → K11** | Diputuskan JavaScript/JSX; scaffold diulang |
| B02 | Tanggal rilis game | Fase 9 | belum | Dipakai hitung mundur di `config/site.js` |
| B03 | Domain final | sebelum deploy produksi | belum | Untuk metadata dan OG image |
| B04 | Penyimpanan aset besar: Supabase Storage atau Cloudflare R2 | Fase 3 | belum | Aset 3D tidak boleh masuk `public/` |
| B05 | Cara kontur NPR: inverted hull atau shader | Fase 3 | belum | Rekomendasi: inverted hull, dipakai konsisten |
| B06 | Daftar 6 produk toko awal + harga contoh | Fase 7 | belum | 3 fisik + 3 digital |
| B07 | Jam kerja realistis per minggu | Fase 0 | belum | Dasar pembagian cakupan |
| B08 | Daftar model equipment yang sudah ada | Fase 3 | belum | Cek folder Blender sebelum membuat ulang |

---

## 3. Riwayat dokumen

| Tanggal | Perubahan | Oleh |
|---|---|---|
| 15 Des 2026 | Dokumen dibuat, K01–K10 dicatat | Dzaha dan asisten |
