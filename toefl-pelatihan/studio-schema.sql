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
