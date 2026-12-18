// Konfigurasi platform Studio Pelatihan TOEFL (Supabase proyek yang sama dengan Studio Terpadu).
// Anon key memang dirancang untuk dipakai di browser; keamanan dijaga Row Level
// Security di studio-schema.sql. Batas keamanannya jujur: anon dapat membaca
// baris toefl_training_students (termasuk pin_hash) untuk verifikasi login siswa,
// jadi PIN hanya hash tanpa data sensitif dan perlu diganti berkala.
// Jangan pernah menaruh service role key di berkas ini.
window.TOEFL_PELATIHAN_CONFIG = {
  supabaseUrl: "https://yddjsjflzlvjshnmumvh.supabase.co",
  supabaseAnonKey: "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InlkZGpzamZsemx2anNobm11bXZoIiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTcxNzQ1MDEsImV4cCI6MjExMjc1MDUwMX0.u559jamYt5pdG3EZAUkvA5GQ7w4xJN8T66vu6X9zRto"
};
