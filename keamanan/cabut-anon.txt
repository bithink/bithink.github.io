-- =====================================================================
-- #####################################################################
-- #                                                                   #
-- #   JANGAN JALANKAN BERKAS INI SEKARANG.                            #
-- #                                                                   #
-- #   Berkas ini HANYA boleh dijalankan SETELAH:                      #
-- #     1. Edge Function student-login (verifikasi PIN server-side)   #
-- #        sudah LIVE dan teruji, DAN                                 #
-- #     2. klien baru kedua platform pelatihan (yang memakai Edge     #
-- #        Function untuk login, kehadiran, progres, masukan, dan     #
-- #        papan prestasi) sudah TERBIT dan teruji dengan akun        #
-- #        siswa uji di kedua platform.                               #
-- #                                                                   #
-- #   Menjalankannya sebelum itu akan MEMUTUS login siswa,            #
-- #   pencatatan kehadiran/progres, masukan siswa, dan papan          #
-- #   prestasi pada klien yang sekarang live, karena klien lama       #
-- #   membaca/menulis tabel-tabel ini langsung sebagai anon.          #
-- #                                                                   #
-- #####################################################################
--
-- cabut-anon.sql
-- Keamanan K3 (laporan riset-keamanan-data, 19 Des 2026): setelah
-- verifikasi PIN pindah ke Edge Function, cabut policy + grant anon
-- ke data siswa pelatihan agar daftar siswa, pin_hash, kehadiran,
-- dan progres tidak lagi terbaca/dipalsukan pemegang anon key publik.
--
-- Sifat berkas ini:
--   * Idempoten: aman dijalankan lebih dari sekali.
--   * Menjaga data: tidak menghapus tabel/baris apa pun; hanya
--     mencabut policy anon dan grant anon pada tabel siswa,
--     kehadiran, progres, dan masukan kedua platform pelatihan.
--   * Toleran tabel belum ada: tiap tabel dibungkus do-block dengan
--     to_regclass, jadi tabel yang belum dibuat di server dilewati.
--   * Policy admin (allowlist is_admin) tidak disentuh; admin tetap
--     bisa mengelola semua tabel ini.
--   * Jumlah yang dicabut: 12 policy anon (6 per platform) + grant
--     anon pada 8 tabel. Dari 16 policy anon pelatihan, 4 dipertahankan
--     (classes + welcome aktif, kedua platform); 10 policy anon
--     simulasi juga dipertahankan (lihat daftar di bawah).
--
-- SENGAJA TIDAK DICABUT (jangan ditambah ke berkas ini):
--   * anon insert hasil simulasi (simulation_results, tka_results,
--     tka_sd_results, tka_smp_results, utbk_results): peserta tetap
--     mengirim hasil tanpa login.
--   * anon select classes (training_classes, toefl_training_classes):
--     jadwal kelas tetap terbaca klien.
--   * anon select welcome yang aktif (training_welcome_templates,
--     toefl_training_welcome_templates): sambutan tetap tampil.
--
-- URUTAN WAJIB:
--   1. Edge Function student-login live + teruji (termasuk rate limit
--      dan token sesi siswa).
--   2. Klien baru kedua platform terbit; uji login siswa, buka sesi
--      (kehadiran), selesaikan sesi (progres), kirim masukan, dan
--      papan prestasi dengan akun siswa uji.
--   3. Baru jalankan SELURUH berkas ini sekali di SQL Editor.
--   4. Uji SESUDAH: login siswa uji tetap jalan, admin tetap bisa
--      membuka daftar siswa di kedua studio, kirim hasil simulasi
--      tetap masuk, dan permintaan anon langsung ke tabel siswa/
--      kehadiran/progres kini ditolak/kosong.
--   Catatan: siswa yang masih membuka halaman versi lama (cache)
--   akan gagal login/mencatat sampai memuat ulang halaman baru.
--
-- ROLLBACK (darurat, bila klien baru bermasalah):
--   Jalankan ulang bagian policy + grant anon dari skema lokal asal
--   (pelatihan-tka/studio-schema.sql dan
--   toefl-pelatihan/studio-schema.sql). Itu mengembalikan persis
--   keadaan lama, termasuk paparan K3, jadi hanya untuk darurat dan
--   cabut lagi begitu klien baru sehat.
-- =====================================================================

-- Pelatihan TKA

do $$
begin
  if to_regclass('public.training_students') is not null then
    execute 'drop policy if exists training_students_anon_select on public.training_students';
    execute 'revoke select (student_id, nama, track, pin_hash, aktif, kelas, asal_sekolah) on public.training_students from anon';
    execute 'revoke all on table public.training_students from anon';
  end if;
end
$$;

do $$
begin
  if to_regclass('public.training_attendance') is not null then
    execute 'drop policy if exists training_attendance_anon_select on public.training_attendance';
    execute 'drop policy if exists training_attendance_anon_insert on public.training_attendance';
    execute 'revoke select, insert on public.training_attendance from anon';
    execute 'revoke all on table public.training_attendance from anon';
  end if;
end
$$;

do $$
begin
  if to_regclass('public.training_progress') is not null then
    execute 'drop policy if exists training_progress_anon_select on public.training_progress';
    execute 'drop policy if exists training_progress_anon_insert on public.training_progress';
    execute 'revoke select, insert on public.training_progress from anon';
    execute 'revoke all on table public.training_progress from anon';
  end if;
end
$$;

do $$
begin
  if to_regclass('public.training_feedback') is not null then
    execute 'drop policy if exists training_feedback_anon_insert on public.training_feedback';
    execute 'revoke select, insert on public.training_feedback from anon';
    execute 'revoke all on table public.training_feedback from anon';
  end if;
end
$$;

-- Pelatihan TOEFL

do $$
begin
  if to_regclass('public.toefl_training_students') is not null then
    execute 'drop policy if exists toefl_training_students_anon_select on public.toefl_training_students';
    execute 'revoke select (student_id, nama, program, pin_hash, aktif, kelas, asal_sekolah) on public.toefl_training_students from anon';
    execute 'revoke all on table public.toefl_training_students from anon';
  end if;
end
$$;

do $$
begin
  if to_regclass('public.toefl_training_attendance') is not null then
    execute 'drop policy if exists toefl_training_attendance_anon_select on public.toefl_training_attendance';
    execute 'drop policy if exists toefl_training_attendance_anon_insert on public.toefl_training_attendance';
    execute 'revoke select, insert on public.toefl_training_attendance from anon';
    execute 'revoke all on table public.toefl_training_attendance from anon';
  end if;
end
$$;

do $$
begin
  if to_regclass('public.toefl_training_progress') is not null then
    execute 'drop policy if exists toefl_training_progress_anon_select on public.toefl_training_progress';
    execute 'drop policy if exists toefl_training_progress_anon_insert on public.toefl_training_progress';
    execute 'revoke select, insert on public.toefl_training_progress from anon';
    execute 'revoke all on table public.toefl_training_progress from anon';
  end if;
end
$$;

do $$
begin
  if to_regclass('public.toefl_training_feedback') is not null then
    execute 'drop policy if exists toefl_training_feedback_anon_insert on public.toefl_training_feedback';
    execute 'revoke select, insert on public.toefl_training_feedback from anon';
    execute 'revoke all on table public.toefl_training_feedback from anon';
  end if;
end
$$;

-- Muat ulang cache skema PostgREST agar pencabutan langsung berlaku.
notify pgrst, 'reload schema';
