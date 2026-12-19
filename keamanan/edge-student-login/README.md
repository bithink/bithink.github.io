# Edge Function `student-login` — verifikasi PIN siswa server-side

Menutup temuan **K3** laporan keamanan data: browser tidak lagi membaca
`pin_hash`, daftar siswa, kehadiran, dan progres semua siswa lewat anon key,
dan insert kehadiran/progres/masukan tidak lagi bisa dipalsukan atas nama
siswa lain. Admin (Supabase Auth) tidak berubah.

Berkas:

- `index.ts` — function-nya (Deno, tanpa dependensi eksternal; PostgREST
  dipanggil dengan `fetch` + service role dari env function).
- Klien yang sudah diubah: `pelatihan-tka/index.html`,
  `toefl-pelatihan/index.html` (login/mine/board/attendance/progress/
  feedback siswa dan persetujuan orang tua sekali pakai lewat function; **tanpa fallback** membaca `pin_hash`
  publik bila function belum aktif).

## Kontrak API

`POST {supabaseUrl}/functions/v1/student-login`, header
`apikey: <anon key>` + `Content-Type: application/json`.
Function di-deploy `--no-verify-jwt` karena token siswa diterbitkan
function ini sendiri (HMAC-SHA256, berlaku **120 menit**), bukan Supabase Auth.

| action | body | respons sukses |
|---|---|---|
| `login` | `{platform:"tka"\|"toefl", student_id, pin}` | `{token, expires_at, student:{student_id,nama,track\|program,kelas,asal_sekolah,aktif}}` |
| `mine` | `{platform, token}` | `{attendance:[...milik sendiri], progress:[...milik sendiri]}` (kolom sama seperti query klien lama) |
| `board` | `{platform, token}` | `{students:[{student_id,nama,track\|program,kelas,asal_sekolah,aktif}], progress:[{student_id,session_id,skor,selesai_at}]}` — **hanya pemanggil sendiri + calon peraih badge** (selesai >50% sesi sah track/programnya) beserta progres sesi sah mereka; nama/skor siswa lain tidak dikirim. Tanpa `pin_hash`/`wa_number`/`detail`. Bentuk respons sama seperti sebelumnya, klien papan lama tetap bekerja dan peringkatnya tidak berubah (peraih selalu subset calon) |
| `attendance` | `{platform, token, session_id, tanggal, hadir}` | `{ok:true}` — insert ignore-duplicates, `student_id` dari token |
| `progress` | `{platform, token, session_id, jenis, skor, benar, total, detail}` | `{ok:true, tersimpan:boolean}` — `tersimpan:false` berarti skor pertama sudah tercatat |
| `feedback` | `{platform, token, pengirim, nama_pengirim, kategori, session_id, soal_ref, pesan}` | `{ok:true}` — `student_id` dari token |
| `consent-info` | `{token}` | nama siswa/program/teks ringkas/boleh_sendiri (true hanya SMA/TOEFL) laman persetujuan; token salah/kedaluwarsa/sudah dipakai = 404 generik |
| `consent-submit` | `{token, keputusan:"setuju"\|"tidak", pengisi:"orang_tua"\|"sendiri", nama_pengisi, nomor_hp, tanggal_lahir, pernyataan_cukup_umur} — nama+HP+tanggal lahir = tanda tangan digital pengganti tanda tangan basah, wajib untuk setuju maupun tidak dan kedua pengisi; jalur sendiri hanya SMA/TOEFL, wajib centang pernyataan 18+ dan tanggal lahir >=18 (ditolak 400 tanpa membakar link bila belum); tersimpan consent_by/consent_phone/consent_dob/consent_self` | `{ok:true,keputusan}` — simpan `consent_*`, baris `consent_links` dihapus (sekali pakai) |

Validasi `session_id` ketat per platform/track/program (daftar ditanam di
`index.ts`, diturunkan dari `data.js` 19 Des 2026): TKA hanya
`<track siswa>-w01..w15-<materi|uji>` dengan `jenis` yang cocok; TOEFL hanya
`diagnostic-<program>`, `mini-test-<program>`, dan `latihan-<cluster milik
program siswa>` (20 cluster per program, 22 aktivitas). Feedback: TKA id sesi
track sendiri, TOEFL id cluster program sendiri. `session_id` karangan
ditolak `400`, dan baris lama yang tidak sah tidak dikembalikan `mine`/`board`
(progres tidak bisa melewati 100% / badge tanpa belajar; siswa yang dipindah
track/program oleh admin tidak lagi melihat progres track lamanya di dasbor,
admin tetap melihat semuanya). `hadir` selalu dicatat `true` (membuka sesi =
hadir). **Bila `data.js` menambah track/pekan/cluster, daftar di `index.ts`
wajib diperbarui dan function di-deploy ulang**, kalau tidak sesi baru ditolak.

Token membawa klaim `ver` = `token_version` siswa. Reset PIN admin (PATCH
`pin_hash`) menaikkan `token_version` lewat trigger di
`keamanan/batas-kiriman.sql`, sehingga token lama langsung ditolak `401` pada
aksi berikutnya tanpa perubahan klien admin. Sebelum SQL itu dijalankan
(kolom belum ada) function tetap bekerja seperti sebelumnya. Token lama
pra-`ver` ber-TTL 12 jam: secara bawaan **ditolak** sesudah function baru
live (semua siswa login ulang sekali — pilihan teraman, sesi hanya di
`sessionStorage`). Bila ingin masa transisi, set secret
`STUDENT_TOKEN_LEGACY_UNTIL=<epoch detik>` (maks. 12 jam sesudah deploy) sebelum
deploy; token pra-`ver` hanya diterima sampai waktu itu dan hanya bila
`token_version` siswa masih 0. Hapus secret itu sesudah masa transisi lewat.

Galat selalu generik: login gagal (termasuk ID tidak ada / akun nonaktif)
`401 {error:"ID atau PIN tidak cocok."}`; terlalu banyak gagal
`429` + header `Retry-After`; token tidak berlaku/kedaluwarsa/platform
tidak cocok/siswa dinonaktifkan `401`; input tidak valid `400`;
secret belum diset `503 {error:"Layanan login siswa belum aktif, hubungi admin."}`.

Catatan yang masih dibaca klien langsung lewat anon (bukan data siswa):
`*_classes` (timeline jadwal kelas) dan `*_welcome_templates` yang aktif.
Keduanya tetap perlu grant/policy anon select-nya; jangan ikut dicabut
pada langkah SQL di bawah kecuali memang ingin memindahkannya juga.

## Urutan eksekusi persis (jangan dibalik)

Prasyarat: Supabase CLI terpasang dan login, proyek ter-link
(`supabase link --project-ref <ref>`), backup data siswa sudah diambil.

1. **Set secret token** (acak, minimal 32 karakter; jangan pernah masuk
   repo/chat):

   ```bash
   supabase secrets set STUDENT_TOKEN_SECRET="$(openssl rand -base64 48)"
   ```

   `SUPABASE_URL` dan `SUPABASE_SERVICE_ROLE_KEY` otomatis tersedia di
   Edge Functions ter-hosting — tidak perlu (dan jangan) diset manual.
   Untuk `supabase functions serve` lokal, ketiganya diisi lewat berkas
   env lokal di luar repo.
2. **(Opsional, transisi token lama)** Bila siswa yang sedang login tidak
   boleh terputus: `supabase secrets set STUDENT_TOKEN_LEGACY_UNTIL=<epoch
   detik, maks. 12 jam dari sekarang>`. Tanpa ini token 12 jam lama ditolak
   dan semua siswa login ulang sekali (dianjurkan). Urutan dengan SQL:
   function baru aman di-deploy **sebelum** `batas-kiriman.sql` (kolom
   `token_version` belum ada = pemeriksaan `ver` dilewati, log function
   mencatat status 400 dari PostgREST untuk query kolom itu); sesudah SQL
   dijalankan pemeriksaan langsung berlaku tanpa deploy ulang.
3. **Salin function ke layout CLI lalu deploy:**

   ```bash
   mkdir -p supabase/functions/student-login
   cp keamanan/edge-student-login/index.ts supabase/functions/student-login/index.ts
   supabase functions deploy student-login --no-verify-jwt
   ```
4. **Uji manual function** (lihat di bawah) sampai login benar/salah,
   mine, board, attendance, progress, feedback terbukti. Klien lama yang
   masih live tidak terpengaruh langkah 1–4.
5. **Terbitkan klien baru** (`pelatihan-tka/index.html` +
   `toefl-pelatihan/index.html`) lewat gerbang push Ant, lalu uji live:
   login siswa kedua platform, dasbor, papan/badge, buka sesi
   (kehadiran), selesaikan sesi (progres + pesan skor pertama), kirim
   masukan, keluar–masuk lagi, dan sesi lama tanpa token diminta login
   ulang. Pada tahap ini grant anon lama masih ada, jadi rollback klien
   masih mulus.
6. **Baru jalankan SQL pencabutan grant/policy anon** untuk tabel siswa
   kedua platform (berkas SQL terpisah dari agen lain): cabut select
   anon `training_students`/`toefl_training_students` (termasuk
   `pin_hash`), select+insert anon `*_attendance`/`*_progress`, dan
   insert anon `*_feedback`. Pertahankan grant anon `*_classes` dan
   `*_welcome_templates` aktif (lihat catatan di atas) serta seluruh
   policy admin authenticated.
7. **Verifikasi sesudah SQL:** ulangi uji live langkah 5; pastikan anon
   key tidak lagi bisa membaca tabel siswa/kehadiran/progres (query REST
   langsung harus ditolak/kosong); pastikan admin tetap bisa login,
   membuat siswa, reset PIN, dan melihat masukan. Perbarui komentar
   batas keamanan di kedua `config.js` + `studio-schema.sql` agar tidak
   lagi menyatakan `pin_hash` terbaca anon.

## Uji manual (curl)

Ganti `<URL>`, `<ANON_KEY>`, ID, dan PIN dengan nilai uji milik sendiri
(jangan memakai PIN siswa asli di riwayat shell bersama):

```bash
URL="https://<ref>.supabase.co"; ANON="<anon key>"
# Login salah -> 401 generik; ulangi 5x -> percobaan berikutnya 429.
curl -si -X POST "$URL/functions/v1/student-login" \
  -H "apikey: $ANON" -H "Content-Type: application/json" \
  -d '{"action":"login","platform":"tka","student_id":"SD6-001","pin":"000000"}'
# Login benar -> simpan token dari respons.
TOKEN=$(curl -s -X POST "$URL/functions/v1/student-login" \
  -H "apikey: $ANON" -H "Content-Type: application/json" \
  -d '{"action":"login","platform":"tka","student_id":"SD6-001","pin":"<PIN>"}' \
  | python3 -c 'import sys,json;print(json.load(sys.stdin)["token"])')
# Data sendiri + papan (periksa: tidak ada pin_hash / wa_number / detail).
curl -s -X POST "$URL/functions/v1/student-login" \
  -H "apikey: $ANON" -H "Content-Type: application/json" \
  -d "{\"action\":\"mine\",\"platform\":\"tka\",\"token\":\"$TOKEN\"}"
curl -s -X POST "$URL/functions/v1/student-login" \
  -H "apikey: $ANON" -H "Content-Type: application/json" \
  -d "{\"action\":\"board\",\"platform\":\"tka\",\"token\":\"$TOKEN\"}"
# Token platform lain / token diubah satu karakter -> 401.
# attendance/progress/feedback: kirim sekali, lalu ulangi progress yang
# sama -> tersimpan:false dan skor pertama tidak berubah.
```

## Rollback

- **Sebelum langkah 6 (SQL):** cukup terbitkan ulang klien lama; function
  boleh dibiarkan ter-deploy (tidak dipakai klien lama). Sesi siswa baru
  di sessionStorage akan diminta login ulang oleh klien lama? Klien lama
  membaca objek siswa tersimpan apa adanya — token ekstra di dalamnya
  diabaikan, jadi dasbor lama tetap terbuka.
- **Sesudah langkah 6:** rollback harus dua arah — terbitkan klien lama
  **dan** pulihkan grant/policy anon dari `studio-schema.sql` kedua
  platform; tanpa itu login siswa lama gagal karena `pin_hash` tidak
  terbaca anon lagi.
- **Mencabut semua token siswa:** ganti `STUDENT_TOKEN_SECRET`
  (`supabase secrets set ...` lalu deploy ulang bila diminta CLI) —
  semua siswa login ulang, PIN tidak berubah.
- **Menonaktifkan satu siswa** langsung memutus aksinya berikutnya
  (function memeriksa `aktif` tiap permintaan bertoken).

## Keterbatasan yang disadari

- **Rate limit in-memory per instance**: 5 gagal/15 menit per
  platform+ID lalu kunci 15 menit, **ditambah per IP** (dari
  `x-forwarded-for`): 20 gagal/15 menit atau 120 percobaan/15 menit dari
  satu IP mengunci IP itu 15 menit (longgar untuk NAT sekolah/kelas;
  login berhasil tidak mereset catatan IP). State tetap hilang saat cold
  start dan tidak dibagi antar-instance paralel. Ini rem terhadap tebak
  PIN online, bukan dinding. Pengganti yang dirancang: tabel
  `login_attempts` + fungsi SQL atomik (fungsi rate-limit di `index.ts`
  tinggal diganti panggilan RPC; kontrak API dan klien tidak berubah).
- **Hash PIN lama SHA-256 tanpa salt** tetap dipakai agar PIN yang sudah
  dibagikan tidak berubah. Function ini menutup jalur unduh hash oleh
  anon, tetapi bila basis data bocor, PIN 6 digit tetap mudah ditebak
  offline. Tahap berikut: migrasi Argon2id + pepper (secret function)
  saat reset PIN / login berhasil, idealnya PIN lebih panjang untuk
  SMA/TOEFL.
- **Papan prestasi** kini hanya menerima pemanggil sendiri + calon peraih
  badge (>50% sesi sah) dari server; nama, asal sekolah, kelas, dan skor
  siswa lain tidak lagi terkirim ke setiap siswa yang login. Nama calon
  peraih tetap tampil apa adanya (fungsi papan); nama panggilan/inisial
  adalah keputusan produk terpisah.
- **Token 120 menit** di `sessionStorage`: hilang saat tab ditutup, dan
  siapa pun yang memegang token bisa bertindak sebagai siswa itu sampai
  kedaluwarsa, siswa dinonaktifkan, atau PIN direset (`token_version`
  naik, token lama batal). Tidak ada refresh token; siswa yang belajar
  lebih dari 120 menit dalam satu tab akan diminta login ulang pada aksi
  berikutnya — klien menampilkan pesan sesi tidak berlaku.
- Kunci jawaban/bank soal tetap publik di GitHub Pages (tukar tambah
  platform gratis yang sudah dinyatakan); skor progres tetap dilaporkan
  klien, hanya kini terikat token siswa yang benar.
