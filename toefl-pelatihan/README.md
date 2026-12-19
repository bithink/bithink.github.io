# Studio Pelatihan TOEFL Multi-User (ITP + iBT)

Status: **paket lokal siap push, belum diterbitkan.** Push dan eksekusi SQL
menunggu kode "push" dari Ant di chat utama.

Satu studio untuk banyak siswa: siswa login ID + PIN, admin login Supabase
Auth yang sama seperti Studio Terpadu. Alur pelatihan ala kursus skill
bertahap: diagnostic singkat → materi strategi + contoh langkah per skill
cluster → latihan per skill dengan pembahasan langsung → mini-test →
simulasi penuh 7 set TOEFL yang sudah live (4 ITP, 3 iBT format 2026).

## Berkas

- `index.html` — platform satu studio (siswa + admin).
- `data.js` — silabus per skill cluster: strategi, contoh langkah, latihan
  orisinal berpembahasan, diagnostic, mini-test, tautan 7 simulasi.
- `pemetaan-skill.json` — label skill cluster untuk soal 7 set simulasi
  yang sudah ada (id soal → cluster), tanpa mengubah set live.
- `petakan_skill.js` — skrip penghasil pemetaan dari kode set live.
- `config.js` — konfigurasi publik Supabase (proyek yang sama).
- `studio-schema.sql` — tabel `toefl_training_students`,
  `toefl_training_attendance`, `toefl_training_progress`,
  `toefl_training_feedback`. **Belum dijalankan.**
- `validate.py` — validasi data.js + pemetaan + sintaks JS index.html.

## Fitur siswa

- Login ID + PIN (hash SHA-256 diverifikasi di browser), sesi bertahan
  setelah refresh di browser yang sama.
- Diagnostic singkat dan mini-test per program (ITP/iBT).
- Materi per skill cluster: penjelasan strategi, contoh langkah, latihan
  dengan pembahasan langsung per soal.
- Progres per skill cluster (grafik klik-detail), rekomendasi skill
  terlemah dan skill berikutnya.
- Kartu strategi per section (50 kartu: Reading, Listening, Structure,
  Speaking, Writing masing-masing 10) di dasbor siswa, tersaring per
  program ITP/iBT.
- Tautan ke 7 set simulasi penuh.
- Masukan siswa: soal tidak ada jawaban, soal/kunci salah, request soal,
  request tingkat kesulitan, request materi.
- Kehadiran tercatat otomatis saat aktivitas dibuka. Skor pertama per
  aktivitas yang tercatat; pengerjaan ulang menampilkan skor baru tetapi
  tidak menimpa progres.

## Fitur admin

- Login Supabase Auth sama seperti Studio Terpadu.
- Buat ID siswa urut per program (ITP-001, IBT-001) + PIN awal 6 digit
  tampil sekali + nomor WhatsApp; aktif/nonaktif; reset PIN.
- Tombol Kirim ID + PIN via WhatsApp (template terisi) dan Info ke Orang
  Tua (laporan personal menyebut nama Ananda: kehadiran, aktivitas,
  skill yang diperkuat). PIN hanya terisi otomatis saat baru
  dibuat/direset pada sesi admin yang sama; selain itu template menyisakan
  `[isi PIN]`.
- Rekap siswa per program: nama, nomor WhatsApp, kehadiran, aktivitas
  selesai, skill terlemah, aktivitas terakhir.
- Analisa per siswa dan semua siswa: grafik penguasaan skill cluster
  klik-detail + rekomendasi.
- Masukan siswa dengan status baru → dibaca → ditindaklanjuti → selesai.
- Ekspor CSV siswa dan progres.

## Riset pelatihan ala Longman (dasar desain)

Seri *Longman Preparation Course for the TOEFL Test* (Deborah Phillips,
Pearson) memakai pola: diagnostic pre-test per section → skill bernomor
satu per satu (chart + contoh + latihan) → review exercise → mini-test →
complete test → post-test, dengan checklist penilaian diri per skill.
Versi paper/ITP membagi 27 skill Listening, 60 Structure & Written
Expression, 13 Reading; versi iBT memakai pola sama untuk empat skill
tetapi mendahului format 2019/2026, jadi hanya acuan generik.

Yang diambil di sini adalah **gagasan taksonomi dan urutan pelatihannya**,
dirumuskan ulang sebagai skill cluster sendiri (blueprint:
`~/workspace/proactivity/pemetaan-skill-longman-toefl/`). Soal, teks, dan
penjelasan Longman berhak cipta dan **tidak disalin**; semua contoh dan
latihan di `data.js` orisinal.

Sumber yang dirujuk (diakses 18 Desember 2026):

- Ulasan TESL-EJ atas Longman Preparation Course Volume A (rincian
  27/60/13 skill): https://tesl-ej.org/ej09/r6.html
- Daftar isi Longman Preparation Course iBT (diagnostic, skills,
  mini-tests, complete tests):
  https://www.fishpond.com.au/Books/Longman-Preparation-Course-for-TOEFL-Test-Deborah-Phillips-Robin-Phillips/9780132056908
- Deskripsi edisi iBT (diagnostic pre/post-test, 8 mini-test, 2 complete
  test): https://www.abebooks.com/9780131932906/Longman-Preparation-Course-TOEFLR-Test-9780131930/plp
- Google Books, Volume A Skills and Strategies (100 skills and
  strategies, pre/post-test): https://books.google.com/books?id=46rpAfl9EMYC&newbks=0

## Riset Barron's TOEFL (lapisan strategi)

*Barron's TOEFL iBT* (Pamela J. Sharpe) unggul di volume model test penuh
dengan pembahasan mendalam; pendampingnya *TOEFL Strategies and Tips*
memuat strategi pengerjaan dan manajemen waktu per section untuk iBT dan
ITP. Kombinasi yang dipakai di sini: kerangka kursus skill bertahap ala
Longman untuk membangun kemampuan, ditambah lapisan strategi ala Barron's
berupa 50 kartu strategi orisinal per section (manajemen waktu, eliminasi,
parafrase, dan sebagainya) serta penekanan model test berulang lewat 7 set
simulasi. Teks dan soal Barron's berhak cipta dan **tidak disalin**; kartu
dirumuskan sendiri. Kelemahan bersama Longman/Barron's: bukan sumber resmi
ETS dan kesulitan latihan tidak persis tes asli, jadi skor latihan adalah
estimasi, bukan jaminan skor resmi.

Sumber yang dirujuk (diakses 18 Desember 2026): deskripsi edisi Barron's
TOEFL iBT Premium dan TOEFL Strategies and Tips dari penerbit/penjual buku.

## Batas keamanan (jujur)

Sama seperti Pelatihan TKA: login siswa diverifikasi di browser, jadi
peran anon dapat membaca baris `toefl_training_students` termasuk
`pin_hash`; PIN 6 digit secara teori bisa ditebak offline oleh pemegang
anon key publik. Mitigasi: PIN hanya hash, tidak ada data sensitif lain,
akun bisa dinonaktifkan, PIN diganti berkala lewat reset PIN admin, PIN
jangan sama dengan kata sandi penting. Anon tidak bisa mengubah/menghapus
baris; insert kehadiran/progres/masukan hanya untuk siswa ada dan aktif.
Pengelolaan penuh hanya admin terautentikasi. Service role tidak pernah
dipakai. Jalur naik kelas: akun Auth per siswa atau Edge Function.

## Langkah terbit (menunggu kode "push" Ant)

1. Jalankan `studio-schema.sql` sekali di Supabase SQL Editor proyek
   toefl-studio (membuat 4 tabel `toefl_training_*`, tidak mengubah tabel
   lain).
2. Push folder `toefl-pelatihan/` ke repo `bithink/pintaralakita.pages.dev`
   branch `master`.
3. Verifikasi https://pintaralakita.pages.dev/toefl-pelatihan/ HTTP 200 dan
   teks kunci tampil; uji anon baca tabel kosong.
4. Ant login admin, buat ID siswa pertama, kirim ID + PIN via WhatsApp.
