# Simulasi TKA SMP Kelas 7, 8, 9

Satu platform dua mata uji resmi TKA SMP: **Bahasa Indonesia + Matematika**,
30 soal orisinal berpembahasan per kelas per mata uji (total 180 soal).
Kelas 9 format penuh 30 soal/75 menit per mata uji; kelas 7–8 latihan format
sama 60 menit (TKA resmi hanya kelas 9). Bentuk soal PG 20, jawaban benar
lebih dari satu (MCMA) 5, Benar/Salah kompleks 5 per set.

Dasar: Permendikdasmen 9/2025, Perka BSKAP 047/H/AN/2025, riset dan prediksi
TKA SMP 19 Des 2026. Matematika: Bilangan 8, Aljabar 8, Geometri dan
Pengukuran 8, Data dan Peluang 6. Bahasa Indonesia: Tekstual 10,
Inferensial 12, Evaluasi-Apresiasi 8; teks kelas 9 200–250 kata, kelas 7–8
berjenjang lebih pendek. Sebaran per elemen adalah prediksi, bukan kisi-kisi
resmi. Skor adalah skor latihan, bukan nilai resmi.

Fitur: timer, navigasi soal, tanda ragu, autosave lanjut setelah refresh
(browser yang sama), hasil per elemen/kompetensi, review + pembahasan,
unduh JSON. Hasil terkirim otomatis ke tabel `tka_smp_results` di Supabase
proyek yang sama dan tampil di Studio Terpadu menu TKA SMP; skema di
`studio-schema.sql` (salinan teks `studio-schema.txt` untuk dijalankan di
SQL Editor). Menu gabungan SD/SMP/SMA di `../tka/`.

Regenerasi bank: `python3 generate_bank.py` (memvalidasi kuota dan menulis
`bank.js` dari `bank_matematika.py` + `bank_bahasa.py`).
