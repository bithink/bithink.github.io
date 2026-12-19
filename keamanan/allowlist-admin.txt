-- =====================================================================
-- allowlist-admin.sql
-- Keamanan K1 (laporan riset-keamanan-data, 19 Des 2026): policy admin
-- "to authenticated using (true)" diganti memeriksa allowlist email,
-- supaya akun Supabase Auth mana pun TIDAK otomatis menjadi admin.
--
-- Sifat berkas ini:
--   * Idempoten: aman dijalankan lebih dari sekali.
--   * Menjaga data: tidak menghapus tabel/baris apa pun; hanya membuat
--     tabel allowlist + fungsi is_admin() dan mengganti policy admin.
--   * Toleran tabel belum ada: tiap tabel dibungkus do-block dengan
--     to_regclass, jadi tabel yang belum dibuat di server dilewati
--     (bukan menggagalkan seluruh berkas di tengah jalan).
--   * Policy anon TIDAK disentuh: kirim hasil simulasi, login siswa,
--     baca classes, dan baca welcome aktif tetap seperti semula.
--     (Pencabutan anon pelatihan adalah berkas terpisah: cabut-anon.sql,
--     yang hanya boleh dijalankan setelah Edge Function live.)
--
-- Cakupan audit (19 Des 2026): seluruh *.sql di repo lokal + repo UTBK
-- (7 berkas skema) dan seluruh rujukan tabel di kode klien
-- (rest/v1, api("..."), tabel:, konstanta *_TABLE) ditelusuri.
-- Ditemukan tepat 24 tabel: 10 simulasi (simulation/tka/tka_sd/
-- tka_smp/utbk x results+reviews) dan 14 pelatihan (training_* dan
-- toefl_training_* x students/attendance/progress/feedback/classes/
-- marketing_templates/welcome_templates). Ke-24-nya tercakup di
-- berkas ini: 34 policy admin diganti (20 simulasi + 14 pelatihan).
-- Tidak ada tabel hasil simulasi lama di luar daftar itu; satu-satunya
-- nama mirip tabel di klien, tka_ipa_set2_results, adalah kunci
-- localStorage, bukan tabel. Policy anon yang sengaja tidak disentuh:
-- 10 policy simulasi (anon insert hasil + anon tidak bisa membaca)
-- dan 16 policy anon pelatihan (diurus cabut-anon.sql nanti).
--
-- URUTAN WAJIB sebelum menjalankan:
--   1. Pastikan email admin di seed di bawah BENAR dan sama persis
--      (huruf kecil) dengan email akun admin di Supabase Dashboard >
--      Authentication > Users. Bila email login admin berbeda, ganti
--      seed-nya DULU; kalau tidak, admin sendiri akan terkunci dari
--      semua studio/pelatihan setelah berkas ini jalan.
--   2. Uji login admin SEBELUM menjalankan (Studio Terpadu + studio
--      Pelatihan TKA + studio Pelatihan TOEFL) agar kegagalan sesudah
--      bisa dibedakan dari masalah login yang sudah ada.
--   3. Sekalian periksa di dashboard: sign-up publik dan anonymous
--      sign-in dimatikan, dan daftar Authentication > Users hanya
--      berisi akun admin (allowlist ini lapis kedua, bukan pengganti).
--      Cocokkan juga daftar tabel di Table Editor dengan 24 tabel
--      cakupan audit di atas; audit berkas ini berbasis kode lokal,
--      jadi tabel yang pernah dibuat manual langsung di server (bila
--      ada) tidak terlihat dari sini dan policy adminnya harus
--      diganti dengan pola yang sama sebelum dianggap tertutup.
--   4. Jalankan SELURUH berkas ini sekali di SQL Editor.
--   5. Uji lagi SESUDAH: logout lalu login admin, buka Studio Terpadu
--      (sinkronkan), kedua studio pelatihan (daftar siswa tampil),
--      dan pastikan siswa tetap bisa login seperti biasa.
--
-- Menambah/menghapus admin kelak: hanya lewat Dashboard/SQL Editor
-- (peran service/dashboard), karena anon dan authenticated tidak
-- diberi grant apa pun ke tabel admin_users. Contoh menambah admin
-- lain dikerjakan manual di SQL Editor, bukan dari browser.
-- Bila email admin diganti di Auth, masukkan email baru ke allowlist
-- SEBELUM email lama berhenti dipakai.
--
-- ROLLBACK (bila admin terkunci / ada yang rusak):
--   Jalankan ulang bagian policy admin dari skema lokal asal tiap
--   platform (studio-schema.sql / supabase-schema.sql), atau buat
--   ulang policy-policy di berkas ini dengan syarat diganti menjadi
--   using (true) dan with check (true). Tabel admin_users dan fungsi
--   is_admin() boleh dibiarkan; keduanya tidak mengganggu apa pun
--   selama tidak ada policy yang memakainya. Bila terkunci total,
--   SQL Editor di dashboard tetap bisa dipakai untuk memperbaiki
--   isi allowlist karena ia tidak tunduk pada policy ini.
-- =====================================================================

-- ---------------------------------------------------------------------
-- 1) Tabel allowlist admin. Hanya service/dashboard yang mengelola;
--    anon dan authenticated tidak diberi akses tabel sama sekali.
-- ---------------------------------------------------------------------
create table if not exists public.admin_users (
  email text primary key check (email = lower(email) and email <> ''),
  created_at timestamptz not null default now()
);

insert into public.admin_users (email)
values ('antoni.w.widodo@gmail.com')
on conflict (email) do nothing;

alter table public.admin_users enable row level security;

revoke all on table public.admin_users from public, anon, authenticated;

comment on table public.admin_users is
  'Allowlist email admin. Dikelola hanya lewat dashboard/service; '
  'policy admin memeriksa tabel ini lewat public.is_admin().';

-- ---------------------------------------------------------------------
-- 2) Fungsi pemeriksa admin. security definer agar bisa membaca
--    admin_users walau authenticated tidak punya grant ke tabel itu;
--    search_path dikunci ke public. Email diambil dari klaim JWT dan
--    dibandingkan dalam huruf kecil.
-- ---------------------------------------------------------------------
create or replace function public.is_admin()
returns boolean
language sql
stable
security definer
set search_path = public
as $$
  select exists (
    select 1
    from public.admin_users
    where email = lower(coalesce(auth.jwt() ->> 'email', ''))
  )
$$;

revoke all on function public.is_admin() from public, anon;
grant execute on function public.is_admin() to authenticated;

comment on function public.is_admin() is
  'True bila email pada JWT termasuk allowlist public.admin_users.';

-- ---------------------------------------------------------------------
-- 3) Ganti semua policy admin authenticated menjadi memeriksa
--    is_admin(). Nama policy dan perintahnya persis skema lokal;
--    select/delete hanya memakai using, update/all memakai
--    using + with check. Policy anon tidak disentuh.
-- ---------------------------------------------------------------------

-- Simulasi TOEFL

do $$
begin
  if to_regclass('public.simulation_results') is not null then
    execute 'alter table public.simulation_results enable row level security';
    execute 'drop policy if exists "authenticated can read results" on public.simulation_results';
    execute 'create policy "authenticated can read results" on public.simulation_results for select to authenticated using (public.is_admin())';
    execute 'drop policy if exists "authenticated can update results" on public.simulation_results';
    execute 'create policy "authenticated can update results" on public.simulation_results for update to authenticated using (public.is_admin()) with check (public.is_admin())';
    execute 'drop policy if exists "authenticated can delete results" on public.simulation_results';
    execute 'create policy "authenticated can delete results" on public.simulation_results for delete to authenticated using (public.is_admin())';
  end if;
end
$$;

do $$
begin
  if to_regclass('public.simulation_reviews') is not null then
    execute 'alter table public.simulation_reviews enable row level security';
    execute 'drop policy if exists "authenticated manage reviews" on public.simulation_reviews';
    execute 'create policy "authenticated manage reviews" on public.simulation_reviews for all to authenticated using (public.is_admin()) with check (public.is_admin())';
  end if;
end
$$;

-- Simulasi TKA SMA

do $$
begin
  if to_regclass('public.tka_results') is not null then
    execute 'alter table public.tka_results enable row level security';
    execute 'drop policy if exists "authenticated can read tka results" on public.tka_results';
    execute 'create policy "authenticated can read tka results" on public.tka_results for select to authenticated using (public.is_admin())';
    execute 'drop policy if exists "authenticated can update tka results" on public.tka_results';
    execute 'create policy "authenticated can update tka results" on public.tka_results for update to authenticated using (public.is_admin()) with check (public.is_admin())';
    execute 'drop policy if exists "authenticated can delete tka results" on public.tka_results';
    execute 'create policy "authenticated can delete tka results" on public.tka_results for delete to authenticated using (public.is_admin())';
  end if;
end
$$;

do $$
begin
  if to_regclass('public.tka_reviews') is not null then
    execute 'alter table public.tka_reviews enable row level security';
    execute 'drop policy if exists "authenticated manage tka reviews" on public.tka_reviews';
    execute 'create policy "authenticated manage tka reviews" on public.tka_reviews for all to authenticated using (public.is_admin()) with check (public.is_admin())';
  end if;
end
$$;

-- Simulasi TKA SD

do $$
begin
  if to_regclass('public.tka_sd_results') is not null then
    execute 'alter table public.tka_sd_results enable row level security';
    execute 'drop policy if exists "authenticated can read tka results" on public.tka_sd_results';
    execute 'create policy "authenticated can read tka results" on public.tka_sd_results for select to authenticated using (public.is_admin())';
    execute 'drop policy if exists "authenticated can update tka results" on public.tka_sd_results';
    execute 'create policy "authenticated can update tka results" on public.tka_sd_results for update to authenticated using (public.is_admin()) with check (public.is_admin())';
    execute 'drop policy if exists "authenticated can delete tka results" on public.tka_sd_results';
    execute 'create policy "authenticated can delete tka results" on public.tka_sd_results for delete to authenticated using (public.is_admin())';
  end if;
end
$$;

do $$
begin
  if to_regclass('public.tka_sd_reviews') is not null then
    execute 'alter table public.tka_sd_reviews enable row level security';
    execute 'drop policy if exists "authenticated manage tka reviews" on public.tka_sd_reviews';
    execute 'create policy "authenticated manage tka reviews" on public.tka_sd_reviews for all to authenticated using (public.is_admin()) with check (public.is_admin())';
  end if;
end
$$;

-- Simulasi TKA SMP

do $$
begin
  if to_regclass('public.tka_smp_results') is not null then
    execute 'alter table public.tka_smp_results enable row level security';
    execute 'drop policy if exists "authenticated can read tka results" on public.tka_smp_results';
    execute 'create policy "authenticated can read tka results" on public.tka_smp_results for select to authenticated using (public.is_admin())';
    execute 'drop policy if exists "authenticated can update tka results" on public.tka_smp_results';
    execute 'create policy "authenticated can update tka results" on public.tka_smp_results for update to authenticated using (public.is_admin()) with check (public.is_admin())';
    execute 'drop policy if exists "authenticated can delete tka results" on public.tka_smp_results';
    execute 'create policy "authenticated can delete tka results" on public.tka_smp_results for delete to authenticated using (public.is_admin())';
  end if;
end
$$;

do $$
begin
  if to_regclass('public.tka_smp_reviews') is not null then
    execute 'alter table public.tka_smp_reviews enable row level security';
    execute 'drop policy if exists "authenticated manage tka reviews" on public.tka_smp_reviews';
    execute 'create policy "authenticated manage tka reviews" on public.tka_smp_reviews for all to authenticated using (public.is_admin()) with check (public.is_admin())';
  end if;
end
$$;

-- Simulasi UTBK-SNBT

do $$
begin
  if to_regclass('public.utbk_results') is not null then
    execute 'alter table public.utbk_results enable row level security';
    execute 'drop policy if exists "authenticated can read utbk results" on public.utbk_results';
    execute 'create policy "authenticated can read utbk results" on public.utbk_results for select to authenticated using (public.is_admin())';
    execute 'drop policy if exists "authenticated can update utbk results" on public.utbk_results';
    execute 'create policy "authenticated can update utbk results" on public.utbk_results for update to authenticated using (public.is_admin()) with check (public.is_admin())';
    execute 'drop policy if exists "authenticated can delete utbk results" on public.utbk_results';
    execute 'create policy "authenticated can delete utbk results" on public.utbk_results for delete to authenticated using (public.is_admin())';
  end if;
end
$$;

do $$
begin
  if to_regclass('public.utbk_reviews') is not null then
    execute 'alter table public.utbk_reviews enable row level security';
    execute 'drop policy if exists "authenticated manage utbk reviews" on public.utbk_reviews';
    execute 'create policy "authenticated manage utbk reviews" on public.utbk_reviews for all to authenticated using (public.is_admin()) with check (public.is_admin())';
  end if;
end
$$;

-- Pelatihan TKA

do $$
begin
  if to_regclass('public.training_students') is not null then
    execute 'alter table public.training_students enable row level security';
    execute 'drop policy if exists training_students_admin on public.training_students';
    execute 'create policy training_students_admin on public.training_students for all to authenticated using (public.is_admin()) with check (public.is_admin())';
  end if;
end
$$;

do $$
begin
  if to_regclass('public.training_attendance') is not null then
    execute 'alter table public.training_attendance enable row level security';
    execute 'drop policy if exists training_attendance_admin on public.training_attendance';
    execute 'create policy training_attendance_admin on public.training_attendance for all to authenticated using (public.is_admin()) with check (public.is_admin())';
  end if;
end
$$;

do $$
begin
  if to_regclass('public.training_progress') is not null then
    execute 'alter table public.training_progress enable row level security';
    execute 'drop policy if exists training_progress_admin on public.training_progress';
    execute 'create policy training_progress_admin on public.training_progress for all to authenticated using (public.is_admin()) with check (public.is_admin())';
  end if;
end
$$;

do $$
begin
  if to_regclass('public.training_feedback') is not null then
    execute 'alter table public.training_feedback enable row level security';
    execute 'drop policy if exists training_feedback_admin on public.training_feedback';
    execute 'create policy training_feedback_admin on public.training_feedback for all to authenticated using (public.is_admin()) with check (public.is_admin())';
  end if;
end
$$;

do $$
begin
  if to_regclass('public.training_classes') is not null then
    execute 'alter table public.training_classes enable row level security';
    execute 'drop policy if exists training_classes_admin on public.training_classes';
    execute 'create policy training_classes_admin on public.training_classes for all to authenticated using (public.is_admin()) with check (public.is_admin())';
  end if;
end
$$;

do $$
begin
  if to_regclass('public.training_marketing_templates') is not null then
    execute 'alter table public.training_marketing_templates enable row level security';
    execute 'drop policy if exists training_marketing_templates_admin on public.training_marketing_templates';
    execute 'create policy training_marketing_templates_admin on public.training_marketing_templates for all to authenticated using (public.is_admin()) with check (public.is_admin())';
  end if;
end
$$;

do $$
begin
  if to_regclass('public.training_welcome_templates') is not null then
    execute 'alter table public.training_welcome_templates enable row level security';
    execute 'drop policy if exists training_welcome_templates_admin on public.training_welcome_templates';
    execute 'create policy training_welcome_templates_admin on public.training_welcome_templates for all to authenticated using (public.is_admin()) with check (public.is_admin())';
  end if;
end
$$;

-- Pelatihan TOEFL

do $$
begin
  if to_regclass('public.toefl_training_students') is not null then
    execute 'alter table public.toefl_training_students enable row level security';
    execute 'drop policy if exists toefl_training_students_admin on public.toefl_training_students';
    execute 'create policy toefl_training_students_admin on public.toefl_training_students for all to authenticated using (public.is_admin()) with check (public.is_admin())';
  end if;
end
$$;

do $$
begin
  if to_regclass('public.toefl_training_attendance') is not null then
    execute 'alter table public.toefl_training_attendance enable row level security';
    execute 'drop policy if exists toefl_training_attendance_admin on public.toefl_training_attendance';
    execute 'create policy toefl_training_attendance_admin on public.toefl_training_attendance for all to authenticated using (public.is_admin()) with check (public.is_admin())';
  end if;
end
$$;

do $$
begin
  if to_regclass('public.toefl_training_progress') is not null then
    execute 'alter table public.toefl_training_progress enable row level security';
    execute 'drop policy if exists toefl_training_progress_admin on public.toefl_training_progress';
    execute 'create policy toefl_training_progress_admin on public.toefl_training_progress for all to authenticated using (public.is_admin()) with check (public.is_admin())';
  end if;
end
$$;

do $$
begin
  if to_regclass('public.toefl_training_feedback') is not null then
    execute 'alter table public.toefl_training_feedback enable row level security';
    execute 'drop policy if exists toefl_training_feedback_admin on public.toefl_training_feedback';
    execute 'create policy toefl_training_feedback_admin on public.toefl_training_feedback for all to authenticated using (public.is_admin()) with check (public.is_admin())';
  end if;
end
$$;

do $$
begin
  if to_regclass('public.toefl_training_classes') is not null then
    execute 'alter table public.toefl_training_classes enable row level security';
    execute 'drop policy if exists toefl_training_classes_admin on public.toefl_training_classes';
    execute 'create policy toefl_training_classes_admin on public.toefl_training_classes for all to authenticated using (public.is_admin()) with check (public.is_admin())';
  end if;
end
$$;

do $$
begin
  if to_regclass('public.toefl_training_marketing_templates') is not null then
    execute 'alter table public.toefl_training_marketing_templates enable row level security';
    execute 'drop policy if exists toefl_training_marketing_templates_admin on public.toefl_training_marketing_templates';
    execute 'create policy toefl_training_marketing_templates_admin on public.toefl_training_marketing_templates for all to authenticated using (public.is_admin()) with check (public.is_admin())';
  end if;
end
$$;

do $$
begin
  if to_regclass('public.toefl_training_welcome_templates') is not null then
    execute 'alter table public.toefl_training_welcome_templates enable row level security';
    execute 'drop policy if exists toefl_training_welcome_templates_admin on public.toefl_training_welcome_templates';
    execute 'create policy toefl_training_welcome_templates_admin on public.toefl_training_welcome_templates for all to authenticated using (public.is_admin()) with check (public.is_admin())';
  end if;
end
$$;

-- Muat ulang cache skema PostgREST agar policy baru langsung berlaku.
notify pgrst, 'reload schema';
