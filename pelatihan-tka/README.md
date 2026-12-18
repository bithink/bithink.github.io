# Pelatihan TKA — Program 15 Pekan (SD, SMP & SMA)

Platform pelatihan Tes Kemampuan Akademik multi-user: siswa masuk dengan ID + PIN
buatan admin, admin memantau kehadiran, progres materi, dan analisa pemahaman per
siswa. Satu halaman statis (`index.html`) + data jadwal/soal (`data.js`) + Supabase
proyek yang sama dengan Studio Terpadu untuk akun, kehadiran, dan progres.

Program: 15 pekan, Selasa sesi materi dan Jumat sesi uji, 22 Desember 2026 sampai
2 April 2027, 30 sesi per track. Track: `sd4`, `sd5`, `sd6`, `smp7`, `smp8`, `smp9`, `sma-ipa`, `sma-ips`. Admin satu pintu: studio admin yang sama menangani SD/SMP/SMA di platform ini dan TOEFL di `../toefl-pelatihan/` (login admin Supabase Auth yang sama, saling bertautan).
Sesi materi berisi materi ringkas, contoh berlangkah, dan 5 soal latihan; sesi uji
berisi 10 soal berlabel level **Prediksi** (level yang diprediksi keluar) atau
**Lebih Sulit** (di atas level prediksi).

Dasar prediksi (ringkas dari riset 18–19 Desember 2026): kerangka asesmen resmi
BSKAP (Perka 045/H/AN/2025 untuk SMA, 047/H/AN/2025 untuk SD dan SMP),
pelaksanaan TKA 2025/2026, dan pendahulunya AKM/ANBK. TKA SD hanya Bahasa
Indonesia dan Matematika kelas 6 (kelas 4–5 di sini latihan fondasi format
yang sama); TKA SMP resmi kelas 9, Bahasa Indonesia + Matematika 30 soal/75
menit per mata uji (jumlah soal sekunder konsisten), stimulus BI 200–250 kata
(kelas 7–8 di sini fondasi berjenjang dengan stimulus lebih pendek);
TKA SMA tiga mata uji wajib (Bahasa Indonesia, Matematika, Bahasa Inggris)
plus pilihan sesuai jurusan (IPA/IPS). Soal di platform ini soal prediksi
orisinal, bukan soal resmi dan bukan bocoran; proporsi topik per elemen tidak
dipublikasikan penyelenggara, jadi sebaran topik adalah inferensi, bukan
kisi-kisi resmi. Skor di platform skor latihan, bukan nilai TKA.

## Cara pakai siswa

1. Buka halaman platform, pilih **Masuk Siswa**.
2. Masukkan ID siswa (mis. `SD6-001`) dan PIN 6 digit dari admin.
3. Dasbor menampilkan jadwal track-nya, progres sesi selesai (x/30), dan
   rekomendasi pribadi dari topik terlemah + sesi berikutnya.
4. Klik **Buka sesi**: kehadiran tercatat otomatis, lalu baca materi dan contoh,
   kerjakan latihan (5 soal) atau uji (10 soal), dan klik selesai untuk melihat
   skor dan pembahasan langsung. Hasil tersimpan ke server; skor pertama per
   sesi yang tercatat, pengerjaan ulang tidak menimpanya.
5. Sesi login tersimpan di tab browser yang sama (`sessionStorage`), jadi
   memuat ulang halaman tidak membuat keluar. Klik **Keluar** bila memakai
   perangkat bersama.

## Cara pakai admin

1. Buka halaman platform, pilih **Masuk Admin**, login dengan email + kata sandi
   Supabase Auth yang sama dengan Studio Terpadu.
2. **Buat ID login siswa**: isi nama, pilih track, klik buat. ID dibuat urut per
   track (mis. `SD6-001`, `SMAIPA-001`) dan PIN awal 6 digit acak ditampilkan
   **sekali** — catat dan bagikan ke siswa secara pribadi. PIN tidak disimpan
   sebagai teks dan tidak bisa ditampilkan lagi; bila hilang pakai **Reset PIN**
   (PIN lama langsung tidak berlaku). Reset berkala juga mitigasi keamanan.
3. **Daftar siswa**: aktif/nonaktifkan akun, lihat kehadiran per siswa, progres
   x/30, dan sesi terakhir selesai.
4. **Kehadiran per sesi**: pilih track untuk melihat tiap sesi dihadiri berapa
   siswa dan siapa saja.
5. **Analisa pemahaman per siswa**: grafik batang ketepatan per topik/kompetensi
   (klik batang untuk detail per sesi), tren skor uji, riwayat sesi, dan
   rekomendasi otomatis dari topik terlemah + sesi berikutnya.
6. **Ekspor CSV** siswa (termasuk hadir dan progres) dan progres per sesi.

## Langkah aktivasi (sekali, oleh admin/pemilik proyek)

1. Jalankan `studio-schema.sql` sekali di Supabase SQL Editor pada proyek yang
   sama dengan Studio Terpadu. Skrip aman dijalankan ulang; ia membuat tabel
   `training_students`, `training_attendance`, `training_progress` beserta
   Row Level Security-nya. Selama SQL belum dijalankan, platform menampilkan
   pesan jujur bahwa tabel belum dibuat.
2. Pastikan `data.js` (jadwal + soal, kontrak `window.PELATIHAN`) ada di folder
   yang sama; tanpa itu platform menampilkan pesan data belum tersedia dan
   kalender/sesi kosong, tetapi tidak error.
3. Terbitkan folder ini (mis. GitHub Pages) atas keputusan pemilik proyek.
   `config.js` memuat URL proyek + anon key publik yang sama dengan simulasi
   lain; jangan pernah menaruh service role key di folder ini.

## Batas keamanan (jujur)

Login siswa diverifikasi di browser, jadi peran anon dapat membaca baris
`training_students` termasuk `pin_hash`, dan juga kehadiran serta progres.
Artinya pemegang anon key publik (siapa pun yang membuka halaman) secara
teknis dapat mengunduh daftar ID/nama/track/hash PIN dan mencoba menebak PIN
6 digit secara offline, serta membaca skor latihan siswa lain. Mitigasi yang
dipakai: PIN hanya disimpan sebagai hash SHA-256 tanpa data sensitif lain,
akun bisa dinonaktifkan, PIN diganti berkala lewat Reset PIN, dan anon tidak
bisa mengubah/menghapus data maupun menulis untuk siswa nonaktif/tidak ada.
Jangan memakai PIN yang sama dengan kata sandi penting, dan jangan menaruh
data pribadi sensitif di platform ini. Pengelolaan penuh hanya untuk login
admin Supabase Auth. Bila kelak dibutuhkan kerahasiaan lebih kuat, naik kelas
ke akun Supabase Auth per siswa atau verifikasi PIN di Edge Function.
Rincian lengkap ada di komentar `studio-schema.sql`.

## Cakupan berkas

- `index.html` — platform satu halaman (layar awal + kalender, siswa, admin).
- `config.js` — URL + anon key publik Supabase.
- `data.js` — jadwal 15 pekan dan bank soal per track (kontrak
  `window.PELATIHAN`); dibangun dan divalidasi terpisah dari platform.
- `studio-schema.sql` — skema tabel + RLS, dijalankan sekali oleh admin.
- `README.md` — berkas ini.

## Yang belum terverifikasi

- SQL belum dijalankan pada saat berkas ini ditulis, jadi alur login siswa,
  kehadiran, progres, dan pantauan admin belum teruji end-to-end terhadap
  Supabase; yang terverifikasi baru sintaks JavaScript platform.
- Isi `data.js` (kelengkapan 30 sesi/track, 5 soal latihan dan 10 soal uji per
  sesi, kunci dan pembahasan) divalidasi oleh skrip validasi data tersendiri,
  bukan oleh platform ini.
- Jadwal resmi TKA SMA siklus berikutnya dan proporsi topik per elemen belum
  diumumkan penyelenggara per riset 18 Desember 2026; kalender program dan
  sebaran topik di sini adalah rencana pelatihan berbasis inferensi.
