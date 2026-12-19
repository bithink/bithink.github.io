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

-- Studio Simulasi TOEFL: skema hasil simulasi otomatis
-- Jalankan sekali di Supabase Dashboard > SQL Editor.
-- Keamanan: peserta (anon) hanya bisa INSERT hasil; membaca record
-- hanya untuk pengguna terautentikasi (admin studio).

create extension if not exists pgcrypto;

create table if not exists public.simulation_results (
  id uuid primary key default gen_random_uuid(),
  attempt_id uuid not null unique,
  created_at timestamptz not null default now(),
  finished_at timestamptz,
  participant_name text not null check (char_length(participant_name) between 1 and 120),
  participant_contact text check (char_length(participant_contact) <= 160),
  test_type text not null check (test_type in ('ITP','iBT')),
  set_name text not null check (char_length(set_name) <= 80),
  mode text not null default 'full' check (mode in ('full','practice')),
  audio_source text check (audio_source in ('mp3','tts')),
  total_score numeric,
  section_scores jsonb not null default '{}'::jsonb,
  correct_count integer check (correct_count >= 0),
  wrong_count integer check (wrong_count >= 0),
  blank_count integer check (blank_count >= 0),
  duration_seconds integer check (duration_seconds >= 0),
  warnings jsonb not null default '{}'::jsonb,
  category_stats jsonb not null default '{}'::jsonb,
  answers jsonb not null default '[]'::jsonb,
  review jsonb not null default '{}'::jsonb,
  suggestions jsonb not null default '[]'::jsonb,
  target_score numeric,
  user_agent text check (char_length(user_agent) <= 300)
);

create index if not exists simulation_results_created_idx
  on public.simulation_results (created_at desc);
create index if not exists simulation_results_participant_idx
  on public.simulation_results (lower(participant_name));
create index if not exists simulation_results_set_idx
  on public.simulation_results (test_type, set_name);

alter table public.simulation_results enable row level security;

-- SELECT privilege dibutuhkan untuk ON CONFLICT DO NOTHING (ignore-duplicates);
-- tanpa policy SELECT untuk anon, baris tetap tidak terlihat oleh anon (RLS).
grant insert, select on public.simulation_results to anon;
grant select, update, delete on public.simulation_results to authenticated;

-- Peserta dari halaman simulasi GitHub Pages: hanya boleh mengirim hasil.
drop policy if exists "anon can submit results" on public.simulation_results;
create policy "anon can submit results"
  on public.simulation_results
  for insert
  to anon
  with check (true);

-- Policy SELECT kosong agar INSERT ON CONFLICT DO NOTHING (ignore-duplicates)
-- lolos RLS tanpa membuka baris apa pun ke anon.
drop policy if exists "anon cannot read results" on public.simulation_results;
create policy "anon cannot read results"
  on public.simulation_results
  for select
  to anon
  using (false);

-- Studio: admin yang login (Supabase Auth) boleh membaca dan mengelola.
drop policy if exists "authenticated can read results" on public.simulation_results;
create policy "authenticated can read results"
  on public.simulation_results
  for select
  to authenticated
  using (true);

drop policy if exists "authenticated can update results" on public.simulation_results;
create policy "authenticated can update results"
  on public.simulation_results
  for update
  to authenticated
  using (true)
  with check (true);

drop policy if exists "authenticated can delete results" on public.simulation_results;
create policy "authenticated can delete results"
  on public.simulation_results
  for delete
  to authenticated
  using (true);

-- Catatan pengajar dan saran hasil suntingan studio disimpan terpisah
-- agar tidak tertimpa kiriman peserta.
create table if not exists public.simulation_reviews (
  attempt_id uuid primary key references public.simulation_results(attempt_id) on delete cascade,
  teacher_notes text,
  edited_suggestions jsonb,
  updated_at timestamptz not null default now()
);

alter table public.simulation_reviews enable row level security;

grant select, insert, update, delete on public.simulation_reviews to authenticated;

drop policy if exists "authenticated manage reviews" on public.simulation_reviews;
create policy "authenticated manage reviews"
  on public.simulation_reviews
  for all
  to authenticated
  using (true)
  with check (true);
