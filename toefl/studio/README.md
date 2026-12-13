# Hasil simulasi masuk otomatis ke Studio

Alur: peserta selesai simulasi di GitHub Pages → halaman simulasi mengirim
hasil (skor, jawaban per soal, statistik kategori, review, dan saran) ke
Supabase → Studio membaca record dari Supabase setelah admin login.

## Penyiapan sekali saja (gratis)

1. Buat proyek di https://supabase.com (tier gratis).
2. Buka **SQL Editor**, tempel isi `supabase-schema.sql`, jalankan.
3. Buka **Authentication > Users**, buat satu pengguna admin studio
   (email + kata sandi) untuk login membaca record.
4. Buka **Settings > API**, salin **Project URL** dan **anon public key**.
5. Isi keduanya ke `../config.js`, lalu push file itu.
6. Di Studio, panel **Koneksi** → isi Project URL + anon key yang sama,
   lalu login dengan pengguna admin dari langkah 3.

## Keamanan

- Anon key boleh terlihat di browser; Row Level Security membatasi anon
  hanya untuk `INSERT` hasil. Membaca/mengubah/menghapus record wajib
  login admin.
- Setiap pengerjaan punya `attempt_id` unik sehingga kiriman ulang
  (mis. koneksi putus lalu retry) tidak menggandakan record.
- Bila pengiriman gagal, simulasi menyimpan antrean di perangkat peserta
  dan mencoba lagi saat halaman dibuka kembali; unduhan CSV tetap tersedia.

## Isi kiriman tiap simulasi

Nama peserta, jenis/set/mode simulasi, waktu selesai, skor total dan per
section, benar/salah/kosong, durasi, peringatan layar penuh/tab, statistik
per kategori soal, jawaban per soal, ringkasan review, dan saran belajar
otomatis. Catatan pengajar dan saran hasil suntingan disimpan terpisah di
tabel `simulation_reviews`.
