-- =====================================================================
-- persetujuan-link.sql
-- Persetujuan sendiri 18+ (19 Des 2026): siswa SMA/TOEFL yang sudah
-- cukup umur boleh mengisi sendiri dengan pernyataan sudah berusia
-- 18 tahun atau lebih; penanda consent_self=true (false = orang
-- tua/wali). Umur >=18 divalidasi Edge Function dari tanggal lahir.
-- Tanda tangan digital (19 Des 2026): nama + nomor HP +
-- tanggal lahir sebagai pengganti tanda tangan basah, wajib untuk
-- keputusan Setuju maupun Tidak setuju. Disimpan di kolom
-- consent_by (nama), consent_phone (nomor HP ternormalisasi 628...),
-- dan consent_dob (tanggal lahir) tabel siswa kedua platform.
-- Laman persetujuan orang tua per siswa (19 Des 2026): link aman
-- sekali pakai per siswa. Admin membuat link saat ID siswa dibuat
-- (atau buat ulang lewat Edit siswa); orang tua membuka laman
-- /persetujuan/?t=<token>, memilih Setuju/Tidak setuju, dan hasil
-- tersimpan di kolom consent_* tabel siswa platform terkait.
-- Begitu keputusan terkirim (setuju maupun tidak), baris link
-- DIHAPUS server sehingga link yang sama tidak bisa dipakai lagi.
--
-- Keamanan token:
--   * Token acak 32 byte (crypto.getRandomValues di browser admin),
--     dikirim hanya lewat link ke orang tua siswa itu.
--   * Server hanya menyimpan SHA-256 token (token_hash), bukan
--     token aslinya: bocornya tabel ini tidak memberi link yang
--     bisa dipakai.
--   * Satu link aktif per siswa per platform (unique di bawah);
--     membuat link baru menghapus link lama.
--   * Link kedaluwarsa 30 hari; token salah/kedaluwarsa/sudah
--     dipakai dijawab pesan generik yang sama oleh Edge Function.
--   * anon TIDAK punya akses apa pun ke tabel ini. Orang tua tidak
--     membaca tabel langsung: laman persetujuan memanggil Edge
--     Function student-login (aksi consent-info/consent-submit)
--     yang memakai service role di server.
--   * Admin mengelola link hanya lewat policy is_admin()
--     (allowlist email + MFA aal2 dari allowlist-admin.sql dan
--     mfa-admin.sql). Berkas ini TIDAK mendefinisikan ulang
--     is_admin() agar syarat MFA tidak regresi.
--
-- Sifat berkas ini:
--   * Idempoten: aman dijalankan lebih dari sekali.
--   * Menjaga data: tidak menghapus siswa/baris apa pun. Satu-
--     satunya perubahan skema lain: check consent_status kedua
--     tabel siswa diperluas dari ('sudah','belum') menjadi
--     ('sudah','belum','tidak') agar keputusan "Tidak setuju"
--     dari laman persetujuan bisa tersimpan apa adanya.
--   * Toleran tabel siswa belum ada (do-block to_regclass).
--
-- URUTAN WAJIB (agen induk):
--   1. allowlist-admin.sql, mfa-admin.sql, dan batas-kiriman.sql
--      sudah dijalankan (is_admin() + kolom consent_* ada).
--   2. Jalankan SELURUH berkas ini di SQL Editor.
--   3. Deploy ulang Edge Function student-login versi yang memuat
--      aksi consent-info/consent-submit (index.txt terbaru).
--   4. Terbitkan laman /persetujuan/ dan halaman admin terbaru.
--   5. Uji: buat ID siswa uji -> link tampil + ikut template
--      WhatsApp -> buka link -> Setuju -> consent_status='sudah'
--      dan link yang sama dibuka lagi menampilkan "tidak berlaku".
--      Ulangi jalur Tidak setuju dengan siswa uji lain bila perlu,
--      lalu hapus siswa uji lewat menu Hapus siswa.
--
-- ROLLBACK: drop table public.consent_links; lalu terbitkan ulang
-- halaman admin/laman persetujuan versi sebelumnya. Check
-- consent_status boleh dibiarkan memuat 'tidak' (tidak mengganggu);
-- kembalikan ke ('sudah','belum') hanya setelah tidak ada baris
-- berstatus 'tidak'. Kolom consent_* dan data siswa tidak disentuh.
-- =====================================================================

-- ---------------------------------------------------------------------
-- 1) Tabel link persetujuan sekali pakai.
-- ---------------------------------------------------------------------
create table if not exists public.consent_links (
  id uuid primary key default gen_random_uuid(),
  platform text not null check (platform in ('tka', 'toefl')),
  student_id text not null
    check (student_id ~ '^[A-Z0-9][A-Z0-9-]{2,31}$'),
  -- SHA-256 hex token acak 32+ byte; token asli tidak pernah disimpan.
  token_hash text not null unique
    check (token_hash ~ '^[0-9a-f]{64}$'),
  created_at timestamptz not null default now(),
  expires_at timestamptz not null default (now() + interval '30 days'),
  check (expires_at > created_at),
  -- Satu link aktif per siswa: buat ulang = hapus lama, insert baru.
  unique (platform, student_id)
);

alter table public.consent_links enable row level security;

-- anon dan public: tanpa akses sama sekali. authenticated (admin)
-- hanya select/insert/delete dan tetap disaring policy is_admin().
-- service_role untuk Edge Function (grant eksplisit karena tabel
-- ini dibuat setelah grant massal di batas-kiriman.sql).
revoke all on table public.consent_links from public, anon, authenticated;
grant select, insert, delete on table public.consent_links to authenticated;
grant select, insert, update, delete on table public.consent_links
  to service_role;

drop policy if exists "admin manage consent links" on public.consent_links;
create policy "admin manage consent links"
  on public.consent_links
  for all
  to authenticated
  using (public.is_admin())
  with check (public.is_admin());

comment on table public.consent_links is
  'Link persetujuan orang tua sekali pakai per siswa. Hanya SHA-256 '
  'token yang disimpan; baris dihapus Edge Function begitu keputusan '
  'setuju/tidak terkirim, atau saat admin membuat link baru.';

-- ---------------------------------------------------------------------
-- 2) Perluas check consent_status: tambah nilai 'tidak' agar
--    keputusan Tidak setuju tersimpan apa adanya (bukan 'belum').
--    Constraint lama dicari dari katalog (namanya bisa hasil
--    auto-generate) lalu diganti constraint bernama tetap.
-- ---------------------------------------------------------------------
do $$
declare
  t text;
  c record;
begin
  foreach t in array array['training_students', 'toefl_training_students']
  loop
    if to_regclass('public.' || t) is null then
      continue;
    end if;
    -- Hanya bila kolom consent_status memang ada (batas-kiriman.sql).
    if not exists (
      select 1 from information_schema.columns
      where table_schema = 'public' and table_name = t
        and column_name = 'consent_status'
    ) then
      raise notice 'Kolom consent_status belum ada di % — jalankan batas-kiriman.sql dulu.', t;
      continue;
    end if;
    for c in
      select con.conname
      from pg_constraint con
      join pg_class rel on rel.oid = con.conrelid
      join pg_namespace nsp on nsp.oid = rel.relnamespace
      where nsp.nspname = 'public' and rel.relname = t
        and con.contype = 'c'
        and pg_get_constraintdef(con.oid) ilike '%consent_status%'
    loop
      execute format('alter table public.%I drop constraint %I', t, c.conname);
    end loop;
    execute format(
      'alter table public.%I add constraint %I '
      'check (consent_status in (''sudah'', ''belum'', ''tidak''))',
      t, t || '_consent_status_check');
  end loop;
end
$$;

-- ---------------------------------------------------------------------
-- 3) Kolom tanda tangan digital consent_phone + consent_dob +
--    penanda consent_self (true = diisi siswa sendiri 18+) di kedua
--    tabel siswa (idempoten). consent_by yang sudah ada = nama.
--    anon tidak diberi grant kolom ini; hanya admin is_admin() dan
--    Edge Function service role yang membaca/menulisnya.
-- ---------------------------------------------------------------------
do $$
declare
  t text;
begin
  foreach t in array array['training_students', 'toefl_training_students']
  loop
    if to_regclass('public.' || t) is null then
      continue;
    end if;
    execute format(
      'alter table public.%I add column if not exists consent_phone text '
      'check (consent_phone is null or consent_phone ~ ''^628[0-9]{7,12}$'')', t);
    execute format(
      'alter table public.%I add column if not exists consent_dob date '
      'check (consent_dob is null or (consent_dob > date ''1900-01-01'' '
      'and consent_dob < current_date))', t);
    execute format(
      'alter table public.%I add column if not exists consent_self '
      'boolean not null default false', t);
    execute format('revoke select (consent_phone, consent_dob, '
      'consent_self) on table public.%I from anon', t);
  end loop;
end
$$;

-- ---------------------------------------------------------------------
-- 4) Bersihkan link yang sudah kedaluwarsa (aman diulang; link
--    kedaluwarsa memang sudah tidak bisa dipakai Edge Function).
-- ---------------------------------------------------------------------
delete from public.consent_links where expires_at <= now();

notify pgrst, 'reload schema';
