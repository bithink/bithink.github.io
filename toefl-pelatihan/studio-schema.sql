-- =====================================================================
-- #####################################################################
-- #                                                                   #
-- #   PERINGATAN ANTI-REGRESI KEAMANAN — BACA SEBELUM MENJALANKAN.    #
-- #                                                                   #
-- #   Berkas skema asal ini memuat policy admin lama                  #
-- #   "to authenticated using (true)" dan grant/policy anon lama.     #
-- #   Menjalankannya ulang di server yang sudah diamankan akan        #
-- #   MENGEMBALIKAN keadaan tidak aman itu: akun Supabase Auth        #
-- #   mana pun menjadi admin lagi dan data siswa kembali terbaca      #
-- #   pemegang anon key publik.                                       #
-- #                                                                   #
-- #   JANGAN jalankan berkas ini ulang, kecuali untuk membuat         #
-- #   tabel yang benar-benar belum ada — dan bila terpaksa, WAJIB     #
-- #   segera sesudahnya menjalankan ulang, berurutan:                 #
-- #     1. keamanan/allowlist-admin.sql                               #
-- #     2. keamanan/cabut-anon.sql                                    #
-- #        (hanya bila Edge Function student-login + klien baru       #
-- #         sudah live; lihat peringatan di berkas itu)               #
-- #     3. keamanan/batas-kiriman.sql                                 #
-- #     4. keamanan/mfa-admin.sql                                     #
-- #        (hanya bila Ant sudah enroll MFA dan login aal2;           #
-- #         lihat peringatan besar di berkas itu)                     #
-- #   lalu uji ulang login admin, login siswa, dan kirim hasil        #
-- #   simulasi sebelum menganggap selesai.                            #
-- #                                                                   #
-- #####################################################################
-- =====================================================================

-- Skema platform Studio Pelatihan TOEFL (multi-user: siswa ID+PIN, admin Supabase Auth).
-- Jalankan SEKALI di Supabase SQL Editor pada proyek yang sama dengan
-- Studio Terpadu (toefl-studio). Aman dijalankan ulang: tabel dibuat bila
-- belum ada dan policy diganti dengan definisi di berkas ini.
--
-- BATAS KEAMANAN (jujur, baca sebelum menjalankan):
-- 1. Login siswa diverifikasi di browser, jadi peran anon HARUS bisa membaca
--    baris toefl_training_students, termasuk pin_hash. Artinya siapa pun yang tahu
--    URL proyek + anon key publik dapat mengunduh daftar ID siswa, nama,
--    program, dan hash PIN, lalu mencoba menebak PIN 6 digit secara offline
--    (ruang PIN hanya 1.000.000 kemungkinan; SHA-256 tanpa salt cepat diuji).
-- 2. Mitigasi yang dipakai: PIN hanya disimpan sebagai hash (bukan teks),
--    tidak ada data sensitif lain di tabel ini, akun bisa dinonaktifkan
--    admin, dan PIN awal sebaiknya diganti berkala oleh admin (tombol
--    "Reset PIN" di platform). Jangan memakai PIN yang sama dengan kata
--    sandi penting lain, dan jangan menaruh data pribadi sensitif di sini.
-- 3. Anon juga bisa membaca toefl_training_attendance dan toefl_training_progress
--    (dibutuhkan siswa untuk melihat progresnya sendiri; tanpa login
--    Supabase per siswa, RLS tidak bisa membatasi baris "milik sendiri",
--    filter per student_id hanya dilakukan di browser). Kehadiran dan skor
--    latihan karena itu tidak rahasia dari pemegang anon key publik.
-- 4. Anon TIDAK bisa mengubah/menghapus baris apa pun, dan insert
--    kehadiran/progres hanya diterima untuk student_id yang ada dan aktif.
--    Skor pertama per aktivitas (diagnostic/latihan cluster/mini-test) yang
--    tercatat; pengerjaan ulang menampilkan skor baru tetapi tidak menimpa progres.
-- 5. Pengelolaan penuh (buat/nonaktifkan siswa, reset PIN, baca semua data)
--    hanya untuk peran authenticated, yaitu login admin Supabase Auth yang
--    sama dengan Studio Terpadu. JANGAN pernah memakai service role key di
--    browser atau membagikannya; service role melewati seluruh RLS ini.
-- 6. Bila kelak dibutuhkan kerahasiaan yang lebih kuat, jalur naik kelasnya
--    adalah akun Supabase Auth per siswa atau verifikasi PIN di Edge
--    Function, bukan menambah kerumitan di skema ini.

create table if not exists public.toefl_training_students (
  id uuid primary key default gen_random_uuid(),
  student_id text not null unique,
  nama text not null,
  program text not null check (program in ('itp','ibt')),
  wa_number text,
  pin_hash text not null,
  aktif boolean not null default true,
  created_at timestamptz not null default now()
);

create table if not exists public.toefl_training_attendance (
  id uuid primary key default gen_random_uuid(),
  student_id text not null references public.toefl_training_students(student_id) on delete cascade,
  session_id text not null,
  tanggal date not null default current_date,
  hadir boolean not null default true,
  checked_at timestamptz not null default now(),
  unique (student_id, session_id)
);

create table if not exists public.toefl_training_progress (
  id uuid primary key default gen_random_uuid(),
  student_id text not null references public.toefl_training_students(student_id) on delete cascade,
  session_id text not null,
  jenis text not null check (jenis in ('diagnostic','latihan','mini-test')),
  skor numeric not null check (skor >= 0 and skor <= 100),
  benar int not null check (benar >= 0),
  total int not null check (total > 0),
  detail jsonb not null default '{}'::jsonb,
  selesai_at timestamptz not null default now(),
  unique (student_id, session_id),
  check (benar <= total)
);

create index if not exists toefl_training_attendance_student_idx
  on public.toefl_training_attendance (student_id);
create index if not exists toefl_training_progress_student_idx
  on public.toefl_training_progress (student_id);

alter table public.toefl_training_students enable row level security;
alter table public.toefl_training_attendance enable row level security;
alter table public.toefl_training_progress enable row level security;

-- Hak akses dasar: cabut dulu dari anon, lalu beri yang persis dibutuhkan.
revoke all on public.toefl_training_students from anon;
revoke all on public.toefl_training_attendance from anon;
revoke all on public.toefl_training_progress from anon;
-- Anon hanya membaca kolom yang dibutuhkan verifikasi login siswa
-- (pin_hash tetap terbaca; lihat batas keamanan nomor 1 di atas).
grant select (student_id, nama, program, pin_hash, aktif)
  on public.toefl_training_students to anon;
grant select, insert on public.toefl_training_attendance to anon;
grant select, insert on public.toefl_training_progress to anon;
grant select, insert, update, delete
  on public.toefl_training_students, public.toefl_training_attendance, public.toefl_training_progress
  to authenticated;

-- Policy admin: authenticated (login Supabase Auth) kelola penuh.
drop policy if exists toefl_training_students_admin on public.toefl_training_students;
create policy toefl_training_students_admin on public.toefl_training_students
  for all to authenticated using (true) with check (true);

drop policy if exists toefl_training_attendance_admin on public.toefl_training_attendance;
create policy toefl_training_attendance_admin on public.toefl_training_attendance
  for all to authenticated using (true) with check (true);

drop policy if exists toefl_training_progress_admin on public.toefl_training_progress;
create policy toefl_training_progress_admin on public.toefl_training_progress
  for all to authenticated using (true) with check (true);

-- Policy anon terbatas.
drop policy if exists toefl_training_students_anon_select on public.toefl_training_students;
create policy toefl_training_students_anon_select on public.toefl_training_students
  for select to anon using (true);

drop policy if exists toefl_training_attendance_anon_select on public.toefl_training_attendance;
create policy toefl_training_attendance_anon_select on public.toefl_training_attendance
  for select to anon using (true);

drop policy if exists toefl_training_attendance_anon_insert on public.toefl_training_attendance;
create policy toefl_training_attendance_anon_insert on public.toefl_training_attendance
  for insert to anon
  with check (exists (
    select 1 from public.toefl_training_students s
    where s.student_id = toefl_training_attendance.student_id and s.aktif
  ));

drop policy if exists toefl_training_progress_anon_select on public.toefl_training_progress;
create policy toefl_training_progress_anon_select on public.toefl_training_progress
  for select to anon using (true);

drop policy if exists toefl_training_progress_anon_insert on public.toefl_training_progress;
create policy toefl_training_progress_anon_insert on public.toefl_training_progress
  for insert to anon
  with check (exists (
    select 1 from public.toefl_training_students s
    where s.student_id = toefl_training_progress.student_id and s.aktif
  ));

-- Masukan siswa/orang tua: soal tidak ada jawaban/salah, request soal/kesulitan/materi.
create table if not exists public.toefl_training_feedback (
  id uuid primary key default gen_random_uuid(),
  student_id text not null references public.toefl_training_students(student_id) on delete cascade,
  pengirim text not null default 'siswa' check (pengirim in ('siswa','orang-tua')),
  nama_pengirim text check (char_length(nama_pengirim) <= 120),
  kategori text not null check (kategori in ('soal-tidak-ada-jawaban','soal-salah','suara-tidak-jelas','paragraf-tidak-ada','request-soal','request-tingkat-kesulitan','request-materi','request-jadwal','tanya-perkembangan','lainnya')),
  session_id text,
  soal_ref text check (char_length(soal_ref) <= 120),
  pesan text not null check (char_length(pesan) between 1 and 2000),
  status text not null default 'baru' check (status in ('baru','dibaca','ditindaklanjuti','selesai')),
  created_at timestamptz not null default now()
);
create index if not exists toefl_training_feedback_student_idx
  on public.toefl_training_feedback (student_id);
alter table public.toefl_training_feedback enable row level security;
revoke all on public.toefl_training_feedback from anon;
grant insert on public.toefl_training_feedback to anon;
grant select, insert, update, delete on public.toefl_training_feedback to authenticated;
drop policy if exists toefl_training_feedback_admin on public.toefl_training_feedback;
create policy toefl_training_feedback_admin on public.toefl_training_feedback
  for all to authenticated using (true) with check (true);
drop policy if exists toefl_training_feedback_anon_insert on public.toefl_training_feedback;
create policy toefl_training_feedback_anon_insert on public.toefl_training_feedback
  for insert to anon
  with check (exists (
    select 1 from public.toefl_training_students s
    where s.student_id = toefl_training_feedback.student_id and s.aktif
  ));


-- Kelas custom + timeline tersimpan (nama kelas bebas, mis. "Kelas 1 ITP";
-- jumlah pertemuan custom, bawaan 30 di platform).
create table if not exists public.toefl_training_classes (
  id uuid primary key default gen_random_uuid(),
  nama text not null unique check (char_length(nama) between 1 and 120),
  program text not null check (program in ('itp','ibt')),
  tanggal_mulai date not null,
  hari jsonb not null default '[1,3,5]'::jsonb,
  jumlah_pertemuan int not null default 30 check (jumlah_pertemuan between 1 and 200),
  timeline jsonb not null default '[]'::jsonb,
  created_at timestamptz not null default now()
);
alter table public.toefl_training_classes enable row level security;
revoke all on public.toefl_training_classes from anon;
-- Siswa (anon) boleh membaca jadwal kelasnya di dasbor.
grant select on public.toefl_training_classes to anon;
grant select, insert, update, delete on public.toefl_training_classes to authenticated;
drop policy if exists toefl_training_classes_admin on public.toefl_training_classes;
create policy toefl_training_classes_admin on public.toefl_training_classes
  for all to authenticated using (true) with check (true);
drop policy if exists toefl_training_classes_anon_select on public.toefl_training_classes;
create policy toefl_training_classes_anon_select on public.toefl_training_classes
  for select to anon using (true);

-- Siswa terdaftar di kelas mana (nama kelas, boleh kosong).
alter table public.toefl_training_students
  add column if not exists kelas text check (char_length(kelas) <= 120);
grant select (kelas) on public.toefl_training_students to anon;

-- Asal sekolah siswa (tampil di tabel siswa admin dan papan prestasi).
alter table public.toefl_training_students
  add column if not exists asal_sekolah text check (char_length(asal_sekolah) <= 160);
grant select (asal_sekolah) on public.toefl_training_students to anon;
-- Papan prestasi (badge Penguasa TOEFL) dibaca siswa (anon) dari kolom terbatas
-- toefl_training_students (student_id, nama, program, kelas, asal_sekolah, aktif) +
-- agregat toefl_training_progress + timeline toefl_training_classes; policy/grant
-- anon select ketiganya sudah ada di atas. WA tidak diekspos ke papan.

-- Template pemasaran broadcast WhatsApp di server (hanya admin authenticated;
-- anon tidak bisa membaca/menulis). 7 template bawaan di-seed di bawah.
create table if not exists public.toefl_training_marketing_templates (
  id uuid primary key default gen_random_uuid(),
  nama text not null unique check (char_length(nama) between 1 and 160),
  isi text not null check (char_length(isi) between 1 and 8000),
  bawaan boolean not null default false,
  urutan int not null default 100,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
alter table public.toefl_training_marketing_templates enable row level security;
revoke all on public.toefl_training_marketing_templates from anon;
grant select, insert, update, delete on public.toefl_training_marketing_templates to authenticated;
drop policy if exists toefl_training_marketing_templates_admin on public.toefl_training_marketing_templates;
create policy toefl_training_marketing_templates_admin on public.toefl_training_marketing_templates
  for all to authenticated using (true) with check (true);
insert into public.toefl_training_marketing_templates (nama, isi, bawaan, urutan) values
  ($$Undangan bergabung — pendaftaran dibuka$$, $$🔥 Pendaftaran Pelatihan TOEFL dibuka!

30 pertemuan 3x seminggu untuk program itp dan ibt: diagnostic, materi per skill cluster, kartu strategi per section, audio listening dialog, latihan berpembahasan, mini-test, dan 7 set simulasi penuh.

Setiap siswa punya ID login pribadi, kehadiran tercatat otomatis, progres terpantau, dan orang tua menerima info perkembangan Ananda lewat WhatsApp.

Kuota tiap kelas terbatas supaya pendampingan tetap personal. Amankan kursi Ananda sekarang!

Daftar/info: {tautan}$$, true, 1),
  ($$Badge Penguasa TOEFL + Papan Prestasi$$, $$🏆 Siapa Penguasa TOEFL berikutnya?

Di Pelatihan TOEFL, siswa yang menyelesaikan lebih dari 50% aktivitas sampai pembahasan dan mendahului jadwal meraih badge Penguasa TOEFL — Pembelajar Antusias, Pelahap Materi Sulit!

Nama, asal sekolah, kelas, dan progres peraihnya tampil berperingkat di Papan Prestasi yang dilihat seluruh peserta. Bukan sekadar belajar, ini arena pembuktian!

Ayo bergabung dan rebut peringkat teratas: {tautan}$$, true, 2),
  ($$Laporan perkembangan ke orang tua$$, $$Assalamu'alaikum Bapak/Ibu, berikut info perkembangan Ananda {nama} di Pelatihan TOEFL kelas {kelas} ({jenjang}).

Progres Ananda saat ini {progres}. Setiap aktivitas yang selesai sampai pembahasan tercatat di platform, dan kami pantau pemahamannya per topik.

Terima kasih atas dukungan Bapak/Ibu di rumah. Mohon Ananda terus didampingi menjaga ritme belajarnya.

Platform: {tautan}$$, true, 3),
  ($$Awal program — sesi pertama dimulai$$, $$🚀 Pelatihan TOEFL resmi dimulai!

Pelatihan TOEFL kelas {kelas} ({jenjang}) memulai perjalanan pertamanya. Setiap aktivitas ada materi, latihan, dan pembahasan — yang rajin mendahului jadwal berpeluang meraih badge Penguasa TOEFL dan tampil di Papan Prestasi.

Bagi yang belum bergabung, pintu masih terbuka. Jangan sampai Ananda tertinggal start!

Info: {tautan}$$, true, 4),
  ($$Apresiasi siswa mendahului jadwal$$, $$🌟 Selamat, {nama}!

Ananda {nama} dari {sekolah} kelas {kelas} sudah menyelesaikan {progres} dan mendahului jadwal Pelatihan TOEFL. Kerja kerasnya berbuah badge {badge} peringkat {peringkat} di Papan Prestasi yang dilihat seluruh peserta!

Terus melaju, jangan kasih kendor. Siapa menyusul berikutnya?

{tautan}$$, true, 5),
  ($$Ajakan daftar kelas baru$$, $$📣 Kelas baru Pelatihan TOEFL dibuka!

Kelas {kelas} untuk {jenjang} siap dimulai. 30 pertemuan 3x seminggu untuk program itp dan ibt: diagnostic, materi per skill cluster, kartu strategi per section, audio listening dialog, latihan berpembahasan, mini-test, dan 7 set simulasi penuh.

Setiap siswa dipantau progresnya, orang tua menerima laporan perkembangan lewat WhatsApp, dan siswa tercepat meraih badge Penguasa TOEFL di Papan Prestasi.

Tempat terbatas — daftar sekarang sebelum penuh: {tautan}$$, true, 6),
  ($$Pengingat semangat pekan ini$$, $$💪 Semangat pekan ini, para pejuang Pelatihan TOEFL!

Jadwal terus berjalan dan Papan Prestasi terus berubah. Selesaikan aktivitas berikutnya sampai pembahasan, jaga keunggulanmu, dan pertahankan badge Penguasa TOEFL-mu — atau rebut dari yang di atasmu!

Belum bergabung? Ini saatnya mulai: {tautan}$$, true, 7)
on conflict (nama) do nothing;

-- Sambutan selamat datang siswa di server (13 varian inti sama, pembagian
-- dipilih acak tiap login, peluang merata 1:13 atas template aktif; admin bisa
-- menambah/mengedit/menghapus, pembagian menyesuaikan jumlah aktif).
-- Anon hanya membaca template aktif; admin authenticated kelola penuh.
create table if not exists public.toefl_training_welcome_templates (
  id uuid primary key default gen_random_uuid(),
  nama text not null unique check (char_length(nama) between 1 and 160),
  isi text not null check (char_length(isi) between 1 and 8000),
  isi_singkat text check (char_length(isi_singkat) <= 4000),
  urutan int not null default 100,
  aktif boolean not null default true,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
alter table public.toefl_training_welcome_templates enable row level security;
revoke all on public.toefl_training_welcome_templates from anon;
grant select on public.toefl_training_welcome_templates to anon;
grant select, insert, update, delete on public.toefl_training_welcome_templates to authenticated;
drop policy if exists toefl_training_welcome_templates_admin on public.toefl_training_welcome_templates;
create policy toefl_training_welcome_templates_admin on public.toefl_training_welcome_templates
  for all to authenticated using (true) with check (true);
drop policy if exists toefl_training_welcome_templates_anon_select on public.toefl_training_welcome_templates;
create policy toefl_training_welcome_templates_anon_select on public.toefl_training_welcome_templates
  for select to anon using (aktif);
insert into public.toefl_training_welcome_templates (nama, isi, isi_singkat, urutan, aktif) values
  ($$Sambutan 1 — Hangat$$, $$<h2>👋 Selamat datang{sapaan}!</h2><p>Terima kasih atas kepercayaanmu bergabung di <strong>{program}</strong>. Kami senang menyambutmu di perjalanan belajar ini — semoga kita bertumbuh dan maju bersama, selangkah demi selangkah, sampai targetmu tercapai.</p><p>Papan Prestasi ini masih kosong, menunggu nama pertama yang terukir di sana. Selesaikan lebih dari 50% {satuan}mu sampai pembahasan dan dahului jadwal kelasmu, maka badge <strong>🏆 {badge}</strong> — {subjudul} — jadi milikmu, dan namamu tampil di papan ini dilihat seluruh peserta. Jadilah {badge} pertama{sapaan}. Ayo mulai, jangan kasih kendor! 🔥</p>$$, $$<p>👋 Selamat datang{sapaan}! Terima kasih atas kepercayaanmu bergabung di <strong>{program}</strong> — semoga kita maju bersama. Papan di bawah ini menunggumu: selesaikan lebih dari 50% {satuan}mu sampai pembahasan mendahului jadwal, dan namamu ikut terukir sebagai {badge}.</p>$$, 1, true),
  ($$Sambutan 2 — Semangat$$, $$<h2>🔥 Halo{sapaan}, selamat bergabung!</h2><p>Terima kasih sudah mempercayakan perjalanan belajarmu kepada <strong>{program}</strong>. Mulai hari ini kita berjuang bersama — kamu berlatih dengan sungguh-sungguh, kami mendampingi sampai kamu maju selangkah demi selangkah.</p><p>Lihat Papan Prestasi ini: masih kosong, belum ada satu nama pun. Selesaikan lebih dari 50% {satuan}mu sampai pembahasan, dahului jadwal kelasmu, dan badge <strong>🏆 {badge}</strong> — {subjudul} — akan jadi milikmu, tampil dilihat seluruh peserta. Nama pertama di papan itu bisa namamu{sapaan}. Gas mulai sekarang!</p>$$, $$<p>🔥 Halo{sapaan}, selamat bergabung di <strong>{program}</strong>! Terima kasih atas kepercayaanmu — ayo maju bersama. Selesaikan lebih dari 50% {satuan}mu sampai pembahasan mendahului jadwal, dan namamu naik ke papan ini sebagai {badge}.</p>$$, 2, true),
  ($$Sambutan 3 — Bertumbuh$$, $$<h2>🌱 Selamat datang{sapaan}</h2><p>Terima kasih atas kepercayaanmu menanam langkah pertama di <strong>{program}</strong>. Setiap perjalanan besar dimulai dari satu langkah kecil; semoga kita bertumbuh bersama, hari demi hari, sampai buahnya kamu petik sendiri.</p><p>Papan Prestasi ini masih seperti halaman kosong yang menunggu tulisan pertama. Selesaikan lebih dari 50% {satuan}mu sampai pembahasan dan dahului jadwal kelasmu, maka badge <strong>🏆 {badge}</strong> — {subjudul} — terukir untukmu, dilihat seluruh peserta. Tulislah namamu di sana{sapaan}, mulai dari {satuan} pertamamu.</p>$$, $$<p>🌱 Selamat datang{sapaan}, terima kasih atas kepercayaanmu di <strong>{program}</strong> — semoga kita bertumbuh bersama. Selesaikan lebih dari 50% {satuan}mu sampai pembahasan mendahului jadwal, dan namamu terukir di papan ini sebagai {badge}.</p>$$, 3, true),
  ($$Sambutan 4 — Arena pembuktian$$, $$<h2>🎯 Selamat datang{sapaan}. Ini arena pembuktianmu.</h2><p>Terima kasih atas kepercayaanmu bergabung di <strong>{program}</strong>. Di sini kita maju bersama dengan satu cara: berlatih, memahami pembahasan, lalu mengulang sampai benar-benar bisa.</p><p>Papan Prestasi ini masih kosong — belum ada yang membuktikan dirinya. Selesaikan lebih dari 50% {satuan}mu sampai pembahasan dan dahului jadwal kelasmu, badge <strong>🏆 {badge}</strong> — {subjudul} — jadi milikmu dan namamu tampil dilihat seluruh peserta. Buktikan kamulah yang pertama{sapaan}. Mulai sekarang.</p>$$, $$<p>🎯 Selamat datang{sapaan} di <strong>{program}</strong>, terima kasih atas kepercayaanmu — kita maju bersama lewat latihan dan pembahasan. Selesaikan lebih dari 50% {satuan}mu sampai pembahasan mendahului jadwal, dan buktikan namamu layak di papan ini sebagai {badge}.</p>$$, 4, true),
  ($$Sambutan 5 — Jenaka$$, $$<h2>😄 Halo{sapaan}, akhirnya sampai juga!</h2><p>Terima kasih atas kepercayaanmu bergabung di <strong>{program}</strong> — pilihan yang tepat, dan kami tidak akan mengecewakanmu. Semoga kita maju bersama, serius saat belajar, tetap tersenyum saat soal terasa sulit.</p><p>Ngomong-ngomong, Papan Prestasi ini masih kosong melompong, kasihan sekali. Selesaikan lebih dari 50% {satuan}mu sampai pembahasan dan dahului jadwal kelasmu, badge <strong>🏆 {badge}</strong> — {subjudul} — jadi milikmu, namamu tampil dilihat seluruh peserta. Masa papan sebagus ini dibiarkan kosong{sapaan}? Ayo isi dengan namamu!</p>$$, $$<p>😄 Halo{sapaan}, selamat datang di <strong>{program}</strong> dan terima kasih atas kepercayaanmu — semoga kita maju bersama. Selesaikan lebih dari 50% {satuan}mu sampai pembahasan mendahului jadwal, dan isi papan ini dengan namamu sebagai {badge}.</p>$$, 5, true),
  ($$Sambutan 6 — Bersyukur$$, $$<h2>🤲 Selamat datang{sapaan}, kami bersyukur kamu di sini</h2><p>Terima kasih atas kepercayaanmu bergabung di <strong>{program}</strong>. Kepercayaan itu amanah bagi kami; semoga kita bertumbuh dan maju bersama, dan setiap usaha belajarmu berbuah kemajuan yang nyata.</p><p>Papan Prestasi ini masih kosong, menunggu peraih pertamanya. Selesaikan lebih dari 50% {satuan}mu sampai pembahasan dan dahului jadwal kelasmu, maka badge <strong>🏆 {badge}</strong> — {subjudul} — jadi milikmu, tampil dilihat seluruh peserta sebagai teladan. Semoga nama pertamanya adalah namamu{sapaan}. Mulailah dengan niat baik hari ini.</p>$$, $$<p>🤲 Selamat datang{sapaan}, terima kasih atas kepercayaanmu di <strong>{program}</strong> — semoga kita maju bersama dan usahamu berbuah nyata. Selesaikan lebih dari 50% {satuan}mu sampai pembahasan mendahului jadwal, dan namamu tampil di papan ini sebagai {badge}.</p>$$, 6, true),
  ($$Sambutan 7 — Petualangan$$, $$<h2>🧭 Selamat datang di perjalanan baru{sapaan}!</h2><p>Terima kasih atas kepercayaanmu bergabung di <strong>{program}</strong>. Anggap ini peta petualanganmu: setiap {satuan} adalah satu pos, dan kami berjalan bersamamu sampai kamu tiba di tujuan dengan kemajuan yang membanggakan.</p><p>Papan Prestasi ini masih kosong, menunggu penjelajah pertama yang menancapkan benderanya. Selesaikan lebih dari 50% {satuan}mu sampai pembahasan dan dahului jadwal kelasmu, badge <strong>🏆 {badge}</strong> — {subjudul} — jadi milikmu, dilihat seluruh peserta. Bendera pertama itu menunggumu{sapaan}. Langkah pertama, mulai!</p>$$, $$<p>🧭 Selamat datang{sapaan} di <strong>{program}</strong>, terima kasih atas kepercayaanmu — ayo berjalan dan maju bersama. Selesaikan lebih dari 50% {satuan}mu sampai pembahasan mendahului jadwal, dan tancapkan namamu di papan ini sebagai {badge}.</p>$$, 7, true),
  ($$Sambutan 8 — Hormat$$, $$<h2>🙏 Selamat datang{sapaan}</h2><p>Dengan hormat kami ucapkan terima kasih atas kepercayaanmu bergabung di <strong>{program}</strong>. Semoga kebersamaan ini membawa kemajuan bersama: kamu tekun berlatih, kami setia mendampingi dan memantau perkembanganmu.</p><p>Papan Prestasi ini untuk sementara masih kosong, menunggu siswa pertama yang meraihnya. Selesaikan lebih dari 50% {satuan}mu sampai pembahasan dan dahului jadwal kelasmu, maka badge <strong>🏆 {badge}</strong> — {subjudul} — menjadi milikmu, dan namamu ditampilkan di papan ini untuk dilihat seluruh peserta. Kami menantikan namamu di sana{sapaan}. Silakan mulai belajarmu.</p>$$, $$<p>🙏 Selamat datang{sapaan}, terima kasih atas kepercayaanmu bergabung di <strong>{program}</strong> — semoga kita maju bersama. Selesaikan lebih dari 50% {satuan}mu sampai pembahasan mendahului jadwal, dan namamu ditampilkan di papan ini sebagai {badge}.</p>$$, 8, true),
  ($$Sambutan 9 — Calon juara$$, $$<h2>🏅 Halo calon juara{sapaan}!</h2><p>Terima kasih atas kepercayaanmu bergabung di <strong>{program}</strong>. Juara tidak lahir dalam semalam, tetapi lahir dari latihan yang tidak putus — dan di perjalanan itu kita maju bersama, satu {satuan} demi satu {satuan}.</p><p>Papan Prestasi ini masih kosong, podiumnya belum ada yang menaiki. Selesaikan lebih dari 50% {satuan}mu sampai pembahasan dan dahului jadwal kelasmu, badge <strong>🏆 {badge}</strong> — {subjudul} — jadi milikmu, namamu tampil dilihat seluruh peserta. Podium pertama itu untuk yang berani mulai lebih dulu{sapaan}. Ayo naik!</p>$$, $$<p>🏅 Halo calon juara{sapaan}, terima kasih atas kepercayaanmu di <strong>{program}</strong> — kita maju bersama satu {satuan} demi satu {satuan}. Selesaikan lebih dari 50% {satuan}mu sampai pembahasan mendahului jadwal, dan naiklah ke papan ini sebagai {badge}.</p>$$, 9, true),
  ($$Sambutan 10 — Keluarga$$, $$<h2>🏠 Selamat datang di keluarga besar kami{sapaan}!</h2><p>Terima kasih atas kepercayaanmu bergabung di <strong>{program}</strong>. Di sini kamu tidak belajar sendirian — ada guru yang mendampingi dan teman-teman seperjuangan; semoga kita semua bertumbuh dan maju bersama.</p><p>Papan Prestasi keluarga kita ini masih kosong, menunggu nama pertama yang membanggakan. Selesaikan lebih dari 50% {satuan}mu sampai pembahasan dan dahului jadwal kelasmu, badge <strong>🏆 {badge}</strong> — {subjudul} — jadi milikmu, dilihat seluruh peserta. Jadilah kebanggaan pertama kami{sapaan}. Mulai {satuan} pertamamu sekarang.</p>$$, $$<p>🏠 Selamat datang{sapaan} di keluarga <strong>{program}</strong>, terima kasih atas kepercayaanmu — semoga kita maju bersama. Selesaikan lebih dari 50% {satuan}mu sampai pembahasan mendahului jadwal, dan jadilah kebanggaan di papan ini sebagai {badge}.</p>$$, 10, true),
  ($$Sambutan 11 — Bintang$$, $$<h2>⭐ Selamat datang{sapaan}, bintang berikutnya!</h2><p>Terima kasih atas kepercayaanmu bergabung di <strong>{program}</strong>. Setiap siswa punya cahaya kemampuannya sendiri; tugas kita bersama menyalakannya lewat latihan, sampai kamu maju lebih jauh dari yang kamu bayangkan.</p><p>Papan Prestasi ini masih gelap dan kosong, menunggu bintang pertamanya bersinar. Selesaikan lebih dari 50% {satuan}mu sampai pembahasan dan dahului jadwal kelasmu, badge <strong>🏆 {badge}</strong> — {subjudul} — jadi milikmu, namamu bersinar dilihat seluruh peserta. Nyalakan cahayamu{sapaan}, mulai hari ini.</p>$$, $$<p>⭐ Selamat datang{sapaan} di <strong>{program}</strong>, terima kasih atas kepercayaanmu — ayo bersinar dan maju bersama. Selesaikan lebih dari 50% {satuan}mu sampai pembahasan mendahului jadwal, dan namamu bersinar di papan ini sebagai {badge}.</p>$$, 11, true),
  ($$Sambutan 12 — Disiplin$$, $$<h2>⏰ Selamat datang{sapaan}, waktumu mulai berharga</h2><p>Terima kasih atas kepercayaanmu bergabung di <strong>{program}</strong>. Kemajuan bersama lahir dari kedisiplinan kecil yang diulang: datang, berlatih, memahami pembahasan, dan tidak menunda {satuan} berikutnya.</p><p>Papan Prestasi ini masih kosong karena belum ada yang mendahului jadwalnya. Selesaikan lebih dari 50% {satuan}mu sampai pembahasan dan dahului jadwal kelasmu, badge <strong>🏆 {badge}</strong> — {subjudul} — jadi milikmu, tampil dilihat seluruh peserta. Yang disiplin akan tercatat lebih dulu{sapaan}. Mulai tepat waktu, mulai sekarang.</p>$$, $$<p>⏰ Selamat datang{sapaan} di <strong>{program}</strong>, terima kasih atas kepercayaanmu — kemajuan bersama lahir dari disiplin. Selesaikan lebih dari 50% {satuan}mu sampai pembahasan mendahului jadwal, dan namamu tercatat di papan ini sebagai {badge}.</p>$$, 12, true),
  ($$Sambutan 13 — Fajar baru$$, $$<h2>🌅 Selamat datang{sapaan}, hari baru dimulai</h2><p>Terima kasih atas kepercayaanmu bergabung di <strong>{program}</strong>. Semoga hari ini menjadi awal yang baik: kita bertumbuh dan maju bersama, dan kelak kamu menoleh ke belakang sambil bangga pada langkah yang kamu mulai di sini.</p><p>Papan Prestasi ini masih kosong, seperti fajar yang menunggu matahari pertamanya. Selesaikan lebih dari 50% {satuan}mu sampai pembahasan dan dahului jadwal kelasmu, badge <strong>🏆 {badge}</strong> — {subjudul} — jadi milikmu, namamu tampil dilihat seluruh peserta. Jadilah matahari pertama di papan ini{sapaan}. Ayo mulai perjalananmu.</p>$$, $$<p>🌅 Selamat datang{sapaan} di <strong>{program}</strong>, terima kasih atas kepercayaanmu — semoga kita bertumbuh dan maju bersama. Selesaikan lebih dari 50% {satuan}mu sampai pembahasan mendahului jadwal, dan namamu terbit di papan ini sebagai {badge}.</p>$$, 13, true)
on conflict (nama) do nothing;
