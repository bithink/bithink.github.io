-- =====================================================================
-- #####################################################################
-- #                                                                   #
-- #   JANGAN JALANKAN BERKAS INI SEKARANG.                            #
-- #                                                                   #
-- #   Berkas ini HANYA boleh dijalankan SETELAH SEMUA ini terbukti:   #
-- #     1. Ant sudah ENROLL MFA (TOTP) untuk akun admin lewat         #
-- #        halaman admin baru yang sudah LIVE, DAN                    #
-- #     2. Ant sudah berhasil LOGIN ULANG dengan MFA itu sampai       #
-- #        tokennya ber-aal2 (kata sandi + kode TOTP), DAN           #
-- #     3. ketiga halaman admin (Studio Terpadu, Pelatihan TKA,      #
-- #        Pelatihan TOEFL) sudah memakai alur challenge MFA,        #
-- #        sehingga login admin sehari-hari memang menghasilkan      #
-- #        token aal2, bukan hanya kata sandi (aal1).                #
-- #                                                                   #
-- #   Menjalankannya sebelum itu akan MENGUNCI admin sendiri:        #
-- #   login kata sandi tetap berhasil, tetapi semua query studio     #
-- #   ditolak/kosong karena is_admin() menuntut klaim aal='aal2'.    #
-- #                                                                   #
-- #####################################################################
--
-- mfa-admin.sql
-- Keamanan A1 (laporan riset-keamanan-data mendalam, 19 Des 2026):
-- MFA yang diaktifkan di dashboard tidak ter-enforce selama RLS hanya
-- memeriksa email allowlist; token aal1 (kata sandi saja, misalnya
-- kata sandi bocor) tetap admin penuh. Berkas ini menambahkan syarat
-- klaim JWT aal='aal2' ke public.is_admin(), sehingga SEMUA policy
-- admin yang sudah memakai is_admin() (allowlist-admin.sql) otomatis
-- menuntut MFA tanpa mengubah satu policy pun.
--
-- Sifat berkas ini:
--   * Idempoten: aman dijalankan lebih dari sekali (create or replace).
--   * Menjaga data: tidak menghapus tabel/baris apa pun; hanya
--     mengganti definisi satu fungsi.
--   * Prasyarat: allowlist-admin.sql sudah dijalankan (tabel
--     public.admin_users + policy is_admin() sudah ada). Berkas ini
--     tidak membuat allowlist; menjalankannya sebelum allowlist
--     membuat is_admin() menunjuk tabel yang belum ada.
--   * Tidak terpengaruh: Edge Function student-login (service role,
--     melewati RLS), kirim hasil simulasi anon, login siswa, dan SQL
--     Editor dashboard (peran postgres) tetap bekerja seperti semula.
--     Jadi bila admin terkunci, perbaikan tetap bisa dilakukan dari
--     SQL Editor.
--
-- URUTAN WAJIB:
--   1. Terbitkan halaman admin baru beralur MFA (enroll + challenge).
--   2. Ant enroll TOTP, simpan kode pemulihan/faktor cadangan di
--      tempat aman (kehilangan authenticator + berkas ini aktif =
--      harus rollback lewat SQL Editor, lihat di bawah).
--   3. Logout, login lagi dengan kata sandi + kode TOTP di ketiga
--      halaman admin; pastikan data studio tampil.
--   4. BARU jalankan SELURUH berkas ini sekali di SQL Editor.
--   5. Uji SESUDAH: (a) login kata sandi + TOTP -> data tampil;
--      (b) sesi kata sandi saja (aal1, mis. token lama sebelum
--      challenge) -> data studio TIDAK tampil/ditolak;
--      (c) siswa tetap bisa login dan mengirim hasil simulasi.
--
-- ROLLBACK (bila admin terkunci / MFA bermasalah):
--   Jalankan definisi lama di bawah ini di SQL Editor; is_admin()
--   kembali hanya memeriksa allowlist email (keadaan sesudah
--   allowlist-admin.sql, sebelum berkas ini). Data tidak berubah.
--
--     create or replace function public.is_admin()
--     returns boolean
--     language sql
--     stable
--     security definer
--     set search_path = public
--     as $$
--       select exists (
--         select 1
--         from public.admin_users
--         where email = lower(coalesce(auth.jwt() ->> 'email', ''))
--       )
--     $$;
--     notify pgrst, 'reload schema';
--
--   Sesudah rollback, perbaiki alur MFA/enroll dulu sebelum
--   menjalankan berkas ini lagi; jangan biarkan rollback menjadi
--   keadaan permanen tanpa keputusan sadar.
-- =====================================================================

-- is_admin() = email di allowlist DAN sesi sudah melewati MFA (aal2).
-- Klaim aal diisi Supabase Auth: aal1 = satu faktor (kata sandi),
-- aal2 = dua faktor (kata sandi + TOTP). coalesce menjaga token tanpa
-- klaim aal tetap ditolak (bukan lolos karena null).
create or replace function public.is_admin()
returns boolean
language sql
stable
security definer
set search_path = public
as $$
  select coalesce(auth.jwt() ->> 'aal', '') = 'aal2'
     and exists (
       select 1
       from public.admin_users
       where email = lower(coalesce(auth.jwt() ->> 'email', ''))
     )
$$;

-- Grant sama seperti allowlist-admin.sql (diulang agar berkas ini
-- berdiri sendiri bila grant pernah berubah): hanya authenticated
-- yang boleh memanggil; anon/public tidak.
revoke all on function public.is_admin() from public, anon;
grant execute on function public.is_admin() to authenticated;

comment on function public.is_admin() is
  'True bila email JWT termasuk allowlist public.admin_users DAN '
  'klaim aal = aal2 (login sudah melewati MFA/TOTP).';

-- Muat ulang cache skema PostgREST agar definisi baru langsung berlaku.
notify pgrst, 'reload schema';
