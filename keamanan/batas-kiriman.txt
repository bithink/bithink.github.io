-- =====================================================================
-- batas-kiriman.sql
-- Keamanan DB-03 + DB-04 + DB-01 + A5/A2 (laporan riset-keamanan-data
-- mendalam, 19 Des 2026): batas kiriman hasil simulasi, kolom server
-- yang tidak bisa diisi klien, rem bulk-insert anon, kolom
-- persetujuan orang tua (consent), token_version untuk membatalkan
-- token siswa saat reset PIN, FK cascade hapus siswa, dan grant
-- service_role eksplisit untuk Edge Function.
--
-- Sifat berkas ini:
--   * Idempoten: aman dijalankan lebih dari sekali.
--   * Menjaga data lama: tidak menghapus/mengubah baris apa pun.
--     Constraint baru ditambah NOT VALID lalu divalidasi best-effort:
--     NOT VALID tetap berlaku penuh untuk baris BARU (insert/update),
--     sedangkan baris lama yang mungkin melanggar tidak menggagalkan
--     berkas ini dan tidak diubah; kegagalan validasi hanya dicatat
--     sebagai NOTICE untuk diperiksa manual.
--   * Toleran tabel belum ada: tabel yang belum dibuat di server
--     dilewati (to_regclass), bukan menggagalkan seluruh berkas.
--
-- URUTAN WAJIB:
--   1. allowlist-admin.sql sudah dijalankan (helper di berkas ini
--      membaca public.admin_users untuk membedakan admin/non-admin).
--   2. Edge Function student-login versi baru sudah live dan
--      cabut-anon.sql sudah dijalankan. Alasan: berkas ini mencabut
--      grant kolom consent/token_version dari anon dan memasang
--      trigger token_version; keduanya dirancang untuk keadaan
--      sesudah pencabutan anon. (Trigger kolom server sendiri aman
--      kapan pun, tetapi urutan satu paket ini yang diuji.)
--   3. Jalankan SELURUH berkas ini sekali di SQL Editor, baca NOTICE
--      yang muncul (constraint yang belum tervalidasi = ada baris lama
--      di luar batas; periksa, jangan hapus membabi buta).
--   4. Uji SESUDAH: kirim satu hasil simulasi tiap jenis (TOEFL ITP,
--      iBT, TKA SMA, TKA SD/SMP, UTBK) dan pastikan masuk Studio;
--      login siswa, buka sesi, selesaikan sesi, kirim masukan;
--      reset PIN satu siswa uji lalu pastikan token/sesi lamanya
--      ditolak dan login PIN baru berhasil; admin tetap bisa
--      mengelola siswa dan masukan (status masukan bisa diubah admin).
--
-- CATATAN RENTANG SKOR (penting, jangan diseragamkan 0-100):
-- total_score TIDAK berskala sama di semua simulasi. Rentang di bawah
-- mengikuti rumus klien yang live: simulation_results ITP 310-677 dan
-- iBT band 1-6; tka_results dan utbk_results 200-800; tka_sd_results
-- dan tka_smp_results persen 0-100. Constraint 0-100 untuk semuanya
-- akan MENOLAK kiriman sah TOEFL ITP/TKA SMA/UTBK.
--
-- ROLLBACK: constraint/trigger berkas ini bisa dilepas satu per satu
-- (drop constraint/trigger/function bernama keamanan_*/trg_keamanan_*)
-- tanpa menyentuh data. Kolom consent/token_version boleh dibiarkan.
-- Jangan rollback dengan menjalankan ulang studio-schema.sql asal:
-- itu mengembalikan policy using(true) + grant anon (lihat peringatan
-- di kepala berkas-berkas skema asal).
-- =====================================================================

-- ---------------------------------------------------------------------
-- 0) Helper: apakah pemanggil adalah klien non-admin?
--    anon dan authenticated-non-admin = true (kolom server dipaksa).
--    Admin allowlist, service_role (Edge Function), dan postgres
--    (SQL Editor) = false, kecuali trigger yang dinyatakan berlaku
--    untuk semua klien. security definer agar bisa membaca
--    admin_users; hanya mengembalikan boolean tentang pemanggilnya
--    sendiri, tidak membocorkan isi allowlist.
-- ---------------------------------------------------------------------
create or replace function public.keamanan_klien_non_admin()
returns boolean
language sql
stable
security definer
set search_path = public
as $$
  select case coalesce(auth.jwt() ->> 'role', '')
    when 'anon' then true
    when 'authenticated' then not exists (
      select 1 from public.admin_users
      where email = lower(coalesce(auth.jwt() ->> 'email', ''))
    )
    else false
  end
$$;

revoke all on function public.keamanan_klien_non_admin() from public;
grant execute on function public.keamanan_klien_non_admin()
  to anon, authenticated, service_role;

comment on function public.keamanan_klien_non_admin() is
  'True bila pemanggil anon atau authenticated di luar allowlist admin.';

-- ---------------------------------------------------------------------
-- 1) DB-01: grant service_role eksplisit + cabut hak sisa.
--    Proyek yang dibuat sesudah perubahan default Supabase 30 Okt 2026
--    tidak otomatis memberi grant tabel ke service_role, sehingga Edge
--    Function student-login bisa kena 42501 di semua aksi. Sebaliknya
--    anon/authenticated tidak pernah butuh truncate/references/trigger.
-- ---------------------------------------------------------------------
do $$
declare
  t text;
begin
  foreach t in array array[
    'admin_users',
    'simulation_results','simulation_reviews',
    'tka_results','tka_reviews',
    'tka_sd_results','tka_sd_reviews',
    'tka_smp_results','tka_smp_reviews',
    'utbk_results','utbk_reviews',
    'training_students','training_attendance','training_progress',
    'training_feedback','training_classes',
    'training_marketing_templates','training_welcome_templates',
    'toefl_training_students','toefl_training_attendance',
    'toefl_training_progress','toefl_training_feedback',
    'toefl_training_classes','toefl_training_marketing_templates',
    'toefl_training_welcome_templates'
  ] loop
    if to_regclass('public.' || t) is not null then
      execute format('grant all on table public.%I to service_role', t);
      execute format(
        'revoke truncate, references, trigger on table public.%I '
        'from public, anon, authenticated', t);
    end if;
  end loop;
end
$$;

-- ---------------------------------------------------------------------
-- 2) DB-04: batas kiriman hasil simulasi.
--    - total_score sesuai skala sah tiap simulasi (lihat catatan di
--      kepala berkas; null tetap diizinkan seperti skema asal).
--    - panjang teks peserta wajar (mengulang batas skema asal agar
--      tabel yang pernah dibuat manual tanpa check ikut tertutup).
--    - tiap kolom jsonb <= 256 KB dan total jsonb satu baris <= 512 KB
--      (kiriman sah terbesar, jawaban 160 soal UTBK, jauh di bawah itu).
--    - hitungan benar/salah/kosong dan durasi berbatas wajar.
--    Semua NOT VALID + validasi best-effort (data lama dijaga).
-- ---------------------------------------------------------------------
do $$
declare
  cfg record;
  c record;
begin
  for cfg in
    select * from (values
      ('simulation_results',
       'total_score is null or (test_type = ''ITP'' and total_score between 310 and 677) or (test_type = ''iBT'' and total_score between 1 and 6)',
       'pg_column_size(section_scores) <= 262144 and pg_column_size(warnings) <= 262144 and pg_column_size(category_stats) <= 262144 and pg_column_size(answers) <= 262144 and pg_column_size(review) <= 262144 and pg_column_size(suggestions) <= 262144 and pg_column_size(section_scores) + pg_column_size(warnings) + pg_column_size(category_stats) + pg_column_size(answers) + pg_column_size(review) + pg_column_size(suggestions) <= 524288',
       true, true),
      ('tka_results',
       'total_score is null or total_score between 200 and 800',
       'pg_column_size(subject_scores) <= 262144 and pg_column_size(warnings) <= 262144 and pg_column_size(category_stats) <= 262144 and pg_column_size(answers) <= 262144 and pg_column_size(review) <= 262144 and pg_column_size(suggestions) <= 262144 and pg_column_size(subject_scores) + pg_column_size(warnings) + pg_column_size(category_stats) + pg_column_size(answers) + pg_column_size(review) + pg_column_size(suggestions) <= 524288',
       true, true),
      ('tka_sd_results',
       'total_score is null or total_score between 0 and 100',
       'pg_column_size(subject_scores) <= 262144 and pg_column_size(warnings) <= 262144 and pg_column_size(category_stats) <= 262144 and pg_column_size(answers) <= 262144 and pg_column_size(review) <= 262144 and pg_column_size(suggestions) <= 262144 and pg_column_size(subject_scores) + pg_column_size(warnings) + pg_column_size(category_stats) + pg_column_size(answers) + pg_column_size(review) + pg_column_size(suggestions) <= 524288',
       true, true),
      ('tka_smp_results',
       'total_score is null or total_score between 0 and 100',
       'pg_column_size(subject_scores) <= 262144 and pg_column_size(warnings) <= 262144 and pg_column_size(category_stats) <= 262144 and pg_column_size(answers) <= 262144 and pg_column_size(review) <= 262144 and pg_column_size(suggestions) <= 262144 and pg_column_size(subject_scores) + pg_column_size(warnings) + pg_column_size(category_stats) + pg_column_size(answers) + pg_column_size(review) + pg_column_size(suggestions) <= 524288',
       true, true),
      ('utbk_results',
       'total_score is null or total_score between 200 and 800',
       'pg_column_size(subtest_scores) <= 262144 and pg_column_size(topic_stats) <= 262144 and pg_column_size(answers) <= 262144 and pg_column_size(review) <= 262144 and pg_column_size(suggestions) <= 262144 and pg_column_size(subtest_scores) + pg_column_size(topic_stats) + pg_column_size(answers) + pg_column_size(review) + pg_column_size(suggestions) <= 524288',
       false, false)
    ) as v(tabel, skor_expr, jsonb_expr, ada_contact, ada_target)
  loop
    if to_regclass('public.' || cfg.tabel) is null then
      continue;
    end if;

    for c in
      select * from (values
        ('keamanan_skor_range', cfg.skor_expr),
        ('keamanan_jsonb_size', cfg.jsonb_expr),
        ('keamanan_nama_len',
         'char_length(participant_name) between 1 and 120 and char_length(set_name) <= 80 and (user_agent is null or char_length(user_agent) <= 300)'
         || case when cfg.ada_contact
              then ' and (participant_contact is null or char_length(participant_contact) <= 160)'
              else '' end),
        ('keamanan_hitung_range',
         '(correct_count is null or correct_count between 0 and 10000) and (wrong_count is null or wrong_count between 0 and 10000) and (blank_count is null or blank_count between 0 and 10000) and (duration_seconds is null or duration_seconds between 0 and 604800)'
         || case when cfg.ada_target
              then ' and (target_score is null or target_score between 0 and 1000)'
              else '' end)
      ) as v(nama, expr)
    loop
      if not exists (
        select 1 from pg_constraint
        where conname = c.nama
          and conrelid = ('public.' || cfg.tabel)::regclass
      ) then
        execute format(
          'alter table public.%I add constraint %I check (%s) not valid',
          cfg.tabel, c.nama, c.expr);
      end if;
      begin
        execute format('alter table public.%I validate constraint %I',
                       cfg.tabel, c.nama);
      exception when others then
        raise notice 'Constraint %.% belum tervalidasi (ada baris lama di luar batas); tetap berlaku untuk baris baru. Periksa manual, data lama tidak diubah.',
          cfg.tabel, c.nama;
      end;
    end loop;

    -- Indeks created_at untuk trigger batas kiriman di bawah.
    execute format(
      'create index if not exists %I on public.%I (created_at desc)',
      cfg.tabel || '_keamanan_created_idx', cfg.tabel);
  end loop;

  -- Tabel review guru: catatan + saran suntingan berbatas wajar.
  for cfg in
    select unnest(array[
      'simulation_reviews','tka_reviews','tka_sd_reviews',
      'tka_smp_reviews','utbk_reviews'
    ]) as tabel
  loop
    if to_regclass('public.' || cfg.tabel) is null then
      continue;
    end if;
    if not exists (
      select 1 from pg_constraint
      where conname = 'keamanan_review_size'
        and conrelid = ('public.' || cfg.tabel)::regclass
    ) then
      execute format(
        'alter table public.%I add constraint keamanan_review_size check '
        '((teacher_notes is null or char_length(teacher_notes) <= 10000) '
        'and (edited_suggestions is null or pg_column_size(edited_suggestions) <= 262144)) not valid',
        cfg.tabel);
    end if;
    begin
      execute format('alter table public.%I validate constraint keamanan_review_size',
                     cfg.tabel);
    exception when others then
      raise notice 'Constraint %.keamanan_review_size belum tervalidasi; tetap berlaku untuk baris baru.',
        cfg.tabel;
    end;
  end loop;

  -- detail progres pelatihan: Edge membatasi 8 KB; batas DB 64 KB.
  for cfg in
    select unnest(array['training_progress','toefl_training_progress']) as tabel
  loop
    if to_regclass('public.' || cfg.tabel) is null then
      continue;
    end if;
    if not exists (
      select 1 from pg_constraint
      where conname = 'keamanan_detail_size'
        and conrelid = ('public.' || cfg.tabel)::regclass
    ) then
      execute format(
        'alter table public.%I add constraint keamanan_detail_size check '
        '(pg_column_size(detail) <= 65536) not valid', cfg.tabel);
    end if;
    begin
      execute format('alter table public.%I validate constraint keamanan_detail_size',
                     cfg.tabel);
    exception when others then
      raise notice 'Constraint %.keamanan_detail_size belum tervalidasi; tetap berlaku untuk baris baru.',
        cfg.tabel;
    end;
  end loop;
end
$$;

-- ---------------------------------------------------------------------
-- 3) DB-03: kolom server tidak bisa diisi klien.
--    Trigger BEFORE INSERT/UPDATE memaksa nilai server untuk klien
--    non-admin. Trigger dipilih menggantikan revoke insert per kolom:
--    grant insert level tabel menelan revoke per kolom, dan daftar
--    kolom grant eksplisit rapuh (satu kolom klien terlewat = semua
--    kiriman peserta gagal). Hasil perlindungannya setara: nilai
--    kiriman klien untuk kolom-kolom ini selalu ditimpa server.
--    Nama trigger berawalan a_/z_ disengaja: urutan eksekusi trigger
--    BEFORE sejenis adalah alfabetis, paksa-waktu (a_) harus jalan
--    sebelum hitung batas kiriman (z_) di bagian 4.
-- ---------------------------------------------------------------------

-- Hasil simulasi: created_at = waktu server; finished_at tidak boleh
-- di masa depan (spam bertanggal masa depan tidak lagi mendorong hasil
-- asli keluar dari limit Studio).
create or replace function public.keamanan_trg_results_server()
returns trigger
language plpgsql
security definer
set search_path = public
as $$
begin
  if public.keamanan_klien_non_admin() then
    new.created_at := now();
    if new.finished_at is not null
       and new.finished_at > now() + interval '5 minutes' then
      new.finished_at := now();
    end if;
  end if;
  return new;
end
$$;

-- Masukan siswa/orang tua: status selalu mulai 'baru' dari klien;
-- hanya admin yang bisa menandai dibaca/ditindaklanjuti/selesai.
create or replace function public.keamanan_trg_feedback_server()
returns trigger
language plpgsql
security definer
set search_path = public
as $$
begin
  if public.keamanan_klien_non_admin() then
    new.status := 'baru';
    new.created_at := now();
  end if;
  return new;
end
$$;

-- Progres: selesai_at = waktu server untuk SEMUA klien API (anon,
-- authenticated, service_role Edge Function) agar penentu seri badge
-- tidak bisa dipalsukan; SQL Editor (postgres) bebas untuk perbaikan
-- manual. Pada update, selesai_at dan kunci baris tidak berubah
-- kecuali oleh admin/postgres.
create or replace function public.keamanan_trg_progress_server()
returns trigger
language plpgsql
security definer
set search_path = public
as $$
begin
  if tg_op = 'INSERT' then
    if coalesce(auth.jwt() ->> 'role', '') in
       ('anon', 'authenticated', 'service_role') then
      new.selesai_at := now();
    end if;
  elsif tg_op = 'UPDATE' and public.keamanan_klien_non_admin() then
    new.selesai_at := old.selesai_at;
    new.student_id := old.student_id;
    new.session_id := old.session_id;
  end if;
  return new;
end
$$;

-- Kehadiran: membuka sesi = hadir. hadir=false dari klien tidak boleh
-- mengunci baris (unique student_id+session_id); checked_at waktu
-- server; tanggal dijepit ke hari ini bila menyimpang lebih 2 hari.
create or replace function public.keamanan_trg_attendance_server()
returns trigger
language plpgsql
security definer
set search_path = public
as $$
begin
  if coalesce(auth.jwt() ->> 'role', '') in
     ('anon', 'authenticated', 'service_role') then
    new.hadir := true;
    new.checked_at := now();
    if new.tanggal is null
       or abs(new.tanggal - current_date) > 2 then
      new.tanggal := current_date;
    end if;
  end if;
  return new;
end
$$;

-- Review guru: updated_at waktu server untuk klien non-admin.
create or replace function public.keamanan_trg_reviews_server()
returns trigger
language plpgsql
security definer
set search_path = public
as $$
begin
  if public.keamanan_klien_non_admin() then
    new.updated_at := now();
  end if;
  return new;
end
$$;

do $$
declare
  t text;
begin
  foreach t in array array[
    'simulation_results','tka_results','tka_sd_results',
    'tka_smp_results','utbk_results'
  ] loop
    if to_regclass('public.' || t) is not null then
      execute format('drop trigger if exists trg_keamanan_a_server on public.%I', t);
      execute format(
        'create trigger trg_keamanan_a_server before insert on public.%I '
        'for each row execute function public.keamanan_trg_results_server()', t);
    end if;
  end loop;

  foreach t in array array[
    'simulation_reviews','tka_reviews','tka_sd_reviews',
    'tka_smp_reviews','utbk_reviews'
  ] loop
    if to_regclass('public.' || t) is not null then
      execute format('drop trigger if exists trg_keamanan_a_server on public.%I', t);
      execute format(
        'create trigger trg_keamanan_a_server before insert or update on public.%I '
        'for each row execute function public.keamanan_trg_reviews_server()', t);
    end if;
  end loop;

  foreach t in array array['training_feedback','toefl_training_feedback'] loop
    if to_regclass('public.' || t) is not null then
      execute format('drop trigger if exists trg_keamanan_a_server on public.%I', t);
      execute format(
        'create trigger trg_keamanan_a_server before insert on public.%I '
        'for each row execute function public.keamanan_trg_feedback_server()', t);
    end if;
  end loop;

  foreach t in array array['training_progress','toefl_training_progress'] loop
    if to_regclass('public.' || t) is not null then
      execute format('drop trigger if exists trg_keamanan_a_server on public.%I', t);
      execute format(
        'create trigger trg_keamanan_a_server before insert or update on public.%I '
        'for each row execute function public.keamanan_trg_progress_server()', t);
    end if;
  end loop;

  foreach t in array array['training_attendance','toefl_training_attendance'] loop
    if to_regclass('public.' || t) is not null then
      execute format('drop trigger if exists trg_keamanan_a_server on public.%I', t);
      execute format(
        'create trigger trg_keamanan_a_server before insert on public.%I '
        'for each row execute function public.keamanan_trg_attendance_server()', t);
    end if;
  end loop;
end
$$;

-- ---------------------------------------------------------------------
-- 4) DB-04: rem bulk-insert anon hasil simulasi.
--    PostgREST menerima array JSON dalam satu POST; tanpa rem, ribuan
--    baris bisa masuk sekaligus menghabiskan kuota. Trigger per baris
--    menghitung baris semenit terakhir (created_at sudah dipaksa
--    server oleh trigger a_ di atas, dan baris-baris awal dalam
--    transaksi bulk yang sama ikut terhitung). Batas 60/menit/tabel:
--    kelas 40 siswa yang selesai bersamaan + retry tetap lolos.
--    Ini rem, bukan dinding: transaksi paralel bisa bersama-sama
--    melewati batas sedikit. Admin/service_role tidak dibatasi.
-- ---------------------------------------------------------------------
create or replace function public.keamanan_trg_batas_kiriman()
returns trigger
language plpgsql
security definer
set search_path = public
as $$
declare
  jumlah bigint;
begin
  if coalesce(auth.jwt() ->> 'role', '') <> 'anon' then
    return new;
  end if;
  execute format(
    'select count(*) from public.%I where created_at > now() - interval ''1 minute''',
    tg_table_name)
  into jumlah;
  if jumlah >= 60 then
    raise exception 'Batas kiriman tercapai, coba lagi sebentar lagi.'
      using errcode = 'P0001';
  end if;
  return new;
end
$$;

do $$
declare
  t text;
begin
  foreach t in array array[
    'simulation_results','tka_results','tka_sd_results',
    'tka_smp_results','utbk_results'
  ] loop
    if to_regclass('public.' || t) is not null then
      execute format('drop trigger if exists trg_keamanan_z_batas on public.%I', t);
      execute format(
        'create trigger trg_keamanan_z_batas before insert on public.%I '
        'for each row execute function public.keamanan_trg_batas_kiriman()', t);
    end if;
  end loop;
end
$$;

-- ---------------------------------------------------------------------
-- 5) A5 + A2: persetujuan orang tua dan token_version siswa.
--    consent_status 'belum' untuk semua siswa lama (persetujuan belum
--    tercatat, bukan berarti ditolak; teks persetujuan siap pakai ada
--    di keamanan/persetujuan-orang-tua.md). consent TIDAK untuk anon:
--    grant kolomnya dicabut dari public/anon dan hanya authenticated
--    (yang policy-nya is_admin()) yang diberi; cabut-anon.sql sudah
--    mencabut grant tabel anon pada tabel siswa, ini lapis kedua.
--    token_version: naik otomatis tiap pin_hash berubah (trigger),
--    jadi klien admin yang hanya PATCH pin_hash saat reset PIN tidak
--    perlu diubah; Edge Function menolak token ber-ver lama.
-- ---------------------------------------------------------------------
do $$
declare
  t text;
begin
  foreach t in array array['training_students','toefl_training_students'] loop
    if to_regclass('public.' || t) is null then
      continue;
    end if;
    execute format(
      'alter table public.%I '
      'add column if not exists consent_status text not null default ''belum'' '
      'check (consent_status in (''sudah'', ''belum'')), '
      'add column if not exists consent_at timestamptz, '
      'add column if not exists consent_by text '
      'check (consent_by is null or char_length(consent_by) <= 120), '
      'add column if not exists token_version integer not null default 0 '
      'check (token_version >= 0)', t);
    execute format(
      'revoke all (consent_status, consent_at, consent_by, token_version) '
      'on public.%I from public, anon', t);
    execute format(
      'grant select (consent_status, consent_at, consent_by), '
      'insert (consent_status, consent_at, consent_by), '
      'update (consent_status, consent_at, consent_by) '
      'on public.%I to authenticated', t);
    execute format(
      'grant select (token_version) on public.%I to authenticated', t);
  end loop;
end
$$;

-- Reset PIN (pin_hash berubah) menaikkan token_version dan menimpa
-- nilai token_version kiriman klien; siswa baru mulai dari 0.
-- consent_at terisi otomatis saat status pertama kali menjadi 'sudah'
-- dan belum diisi manual.
create or replace function public.keamanan_trg_students_server()
returns trigger
language plpgsql
security definer
set search_path = public
as $$
begin
  if tg_op = 'INSERT' then
    if coalesce(auth.jwt() ->> 'role', '') in
       ('anon', 'authenticated', 'service_role') then
      new.token_version := 0;
    end if;
  elsif tg_op = 'UPDATE' then
    if new.pin_hash is distinct from old.pin_hash then
      new.token_version := old.token_version + 1;
    elsif coalesce(auth.jwt() ->> 'role', '') in
          ('anon', 'authenticated', 'service_role') then
      -- Versi token tidak boleh diturunkan/diubah manual lewat API.
      new.token_version := old.token_version;
    end if;
  end if;
  if new.consent_status = 'sudah' and new.consent_at is null
     and (tg_op = 'INSERT' or old.consent_status is distinct from 'sudah') then
    new.consent_at := now();
  end if;
  return new;
end
$$;

do $$
declare
  t text;
begin
  foreach t in array array['training_students','toefl_training_students'] loop
    if to_regclass('public.' || t) is not null then
      execute format('drop trigger if exists trg_keamanan_a_server on public.%I', t);
      execute format(
        'create trigger trg_keamanan_a_server before insert or update on public.%I '
        'for each row execute function public.keamanan_trg_students_server()', t);
    end if;
  end loop;
end
$$;

-- ---------------------------------------------------------------------
-- 6) A5: hapus siswa harus ikut menghapus kehadiran/progres/masukan
--    (FK on delete cascade) agar UI hapus siswa dan pemenuhan hak
--    hapus subjek data bekerja. Skema asal sudah cascade; bagian ini
--    memeriksa dan memperbaiki bila server ternyata berbeda, tanpa
--    menghapus baris apa pun (FK baru NOT VALID + validasi
--    best-effort; baris yatim lama dilaporkan lewat NOTICE).
-- ---------------------------------------------------------------------
do $$
declare
  pasangan record;
  fk record;
begin
  for pasangan in
    select * from (values
      ('training_attendance', 'training_students'),
      ('training_progress', 'training_students'),
      ('training_feedback', 'training_students'),
      ('toefl_training_attendance', 'toefl_training_students'),
      ('toefl_training_progress', 'toefl_training_students'),
      ('toefl_training_feedback', 'toefl_training_students')
    ) as v(anak, induk)
  loop
    if to_regclass('public.' || pasangan.anak) is null
       or to_regclass('public.' || pasangan.induk) is null then
      continue;
    end if;

    select c.conname, c.confdeltype
      into fk
    from pg_constraint c
    where c.conrelid = ('public.' || pasangan.anak)::regclass
      and c.contype = 'f'
      and c.confrelid = ('public.' || pasangan.induk)::regclass
      and exists (
        select 1 from pg_attribute a
        where a.attrelid = c.conrelid
          and a.attname = 'student_id'
          and a.attnum = any (c.conkey)
      )
    limit 1;

    if fk.conname is not null and fk.confdeltype = 'c' then
      continue; -- sudah cascade
    end if;

    if fk.conname is not null then
      execute format('alter table public.%I drop constraint %I',
                     pasangan.anak, fk.conname);
    end if;
    execute format(
      'alter table public.%I add constraint %I foreign key (student_id) '
      'references public.%I (student_id) on delete cascade not valid',
      pasangan.anak, pasangan.anak || '_student_id_fkey', pasangan.induk);
    begin
      execute format('alter table public.%I validate constraint %I',
                     pasangan.anak, pasangan.anak || '_student_id_fkey');
    exception when others then
      raise notice 'FK %.student_id belum tervalidasi (mungkin ada baris yatim lama); cascade berlaku untuk penghapusan berikutnya sesudah validasi. Periksa manual, data tidak dihapus.',
        pasangan.anak;
    end;
  end loop;
end
$$;

-- Muat ulang cache skema PostgREST agar kolom/constraint baru berlaku.
notify pgrst, 'reload schema';
