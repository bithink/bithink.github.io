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

-- Studio Terpadu — TKA SMP: skema hasil simulasi & latihan otomatis
-- Jalankan sekali di Supabase Dashboard > SQL Editor (proyek yang sama
-- dengan Studio TOEFL). Keamanan: siswa (anon) hanya bisa INSERT hasil;
-- membaca record hanya untuk pengguna terautentikasi (admin studio).

create extension if not exists pgcrypto;

create table if not exists public.tka_smp_results (
  id uuid primary key default gen_random_uuid(),
  attempt_id uuid not null unique,
  created_at timestamptz not null default now(),
  finished_at timestamptz,
  participant_name text not null check (char_length(participant_name) between 1 and 120),
  participant_contact text check (char_length(participant_contact) <= 160),
  grade integer not null check (grade in (7,8,9)),
  set_name text not null check (char_length(set_name) <= 80),
  mode text not null default 'full' check (mode in ('full','practice')),
  subject text check (char_length(subject) <= 80),
  total_score numeric,
  subject_scores jsonb not null default '{}'::jsonb,
  correct_count numeric check (correct_count >= 0),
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

create index if not exists tka_smp_results_created_idx
  on public.tka_smp_results (created_at desc);
create index if not exists tka_smp_results_participant_idx
  on public.tka_smp_results (lower(participant_name));
create index if not exists tka_smp_results_set_idx
  on public.tka_smp_results (grade, set_name);

alter table public.tka_smp_results enable row level security;

grant insert, select on public.tka_smp_results to anon;
grant select, update, delete on public.tka_smp_results to authenticated;

drop policy if exists "anon can submit tka results" on public.tka_smp_results;
create policy "anon can submit tka results"
  on public.tka_smp_results
  for insert
  to anon
  with check (true);

drop policy if exists "anon cannot read tka results" on public.tka_smp_results;
create policy "anon cannot read tka results"
  on public.tka_smp_results
  for select
  to anon
  using (false);

drop policy if exists "authenticated can read tka results" on public.tka_smp_results;
create policy "authenticated can read tka results"
  on public.tka_smp_results
  for select
  to authenticated
  using (true);

drop policy if exists "authenticated can update tka results" on public.tka_smp_results;
create policy "authenticated can update tka results"
  on public.tka_smp_results
  for update
  to authenticated
  using (true)
  with check (true);

drop policy if exists "authenticated can delete tka results" on public.tka_smp_results;
create policy "authenticated can delete tka results"
  on public.tka_smp_results
  for delete
  to authenticated
  using (true);

create table if not exists public.tka_smp_reviews (
  attempt_id uuid primary key references public.tka_smp_results(attempt_id) on delete cascade,
  teacher_notes text,
  edited_suggestions jsonb,
  updated_at timestamptz not null default now()
);

alter table public.tka_smp_reviews enable row level security;

grant select, insert, update, delete on public.tka_smp_reviews to authenticated;

drop policy if exists "authenticated manage tka reviews" on public.tka_smp_reviews;
create policy "authenticated manage tka reviews"
  on public.tka_smp_reviews
  for all
  to authenticated
  using (true)
  with check (true);
