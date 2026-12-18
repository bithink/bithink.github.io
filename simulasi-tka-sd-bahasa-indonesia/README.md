# Simulasi TKA SD Bahasa Indonesia Kelas 4, 5, 6

Simulasi membaca Bahasa Indonesia mencontoh pola Simulasi TKA SD Penalaran
Matematika, mengikuti kerangka TKA SD Perka BSKAP 047/H/AN/2025 dan blueprint
di `~/workspace/proactivity/blueprint-tka-sd-bahasa-indonesia/`.

## Isi

- 90 soal orisinal, 30 per kelas 4, 5, 6. Semua teks karangan sendiri.
- Per kelas: pilihan ganda biasa 20, MCMA jawaban benar lebih dari satu 5,
  kategori Benar/Salah 5.
- Soal berkelompok per stimulus: teks informasi 1 (5 soal), teks informasi
  2 (5), teks fiksi 1 (6), teks fiksi 2 (6), puisi pendek (4), teks singkat
  + bagan/tabel (4).
- Panjang teks prosa: kelas 4 sekitar 104–115 kata, kelas 5 sekitar
  131–158 kata, kelas 6 sekitar 151–154 kata (puisi dan bagan lebih pendek).
- **Skema `element` = kompetensi**: `Tekstual`, `Inferensial`, `Evaluasi`.
  Jenis teks disimpan terpisah di `jenis_teks`; `topic` rinci per soal
  (ide pokok, makna ungkapan, amanat, membaca tabel, dan sebagainya).
  Distribusi kompetensi bergeser naik per kelas: kelas 4 Tekstual 14 /
  Inferensial 10 / Evaluasi 6; kelas 5 10/11/9; kelas 6 8/12/10.
  Proporsi resmi per kompetensi tidak dipublikasikan; pembagian ini
  inferensi mengikuti blueprint.

## Mesin (`index.html`)

Pilih kelas dan nama peserta; kelas 6 format TKA 30 soal/75 menit, kelas
4–5 latihan format sama 30 soal/60 menit (dinyatakan apa adanya karena TKA
resmi hanya kelas 6 dengan dua mata uji Bahasa Indonesia dan Matematika).
Timer, navigasi soal, tanda ragu-ragu, autosave localStorage
(`tka-sd-bi`) yang bisa dilanjutkan setelah refresh, hasil per kompetensi,
review pembahasan dengan stimulus, dan unduh JSON.

Hasil terkirim otomatis ke tabel Supabase `tka_sd_results` yang sama dengan
Matematika SD, dengan `subject="Bahasa Indonesia"` dan
`set_name="TKA SD Bahasa Indonesia Kelas N"`, termasuk `category_stats` per
kompetensi dan saran kompetensi terlemah. Status pengiriman ditampilkan
jujur; bila gagal, peserta diarahkan mengunduh JSON. `config.js` menyalin
pola `simulasi-tka-sd/config.js` (anon key publik yang sama; RLS menjaga
anon hanya bisa INSERT).

## Berkas

- `index.html` — mesin simulasi.
- `bank.js` — bank soal hasil generator.
- `generate_bank.py` — sumber soal + validasi (30 soal/kelas, kuota bentuk
  20/5/5, kunci dalam rentang opsi, PG tepat 1 kunci, MCMA minimal 2 kunci,
  Benar/Salah tidak semua benar, panjang teks prosa per kelas). Jalankan
  `python3 generate_bank.py` di folder ini untuk membuat ulang `bank.js`.
- `config.js` — konfigurasi pengiriman hasil ke Studio Terpadu.

Belum diterbitkan; publikasi mengikuti gerbang Ant.
