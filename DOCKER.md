# FaceAI lokal dengan Docker

Menjalankan Docker ini memberi aplikasi backend dan database lokal. Login akun Django dapat dilakukan tanpa internet di `http://localhost:5173`, selama Docker Desktop dan container berjalan. Google/SSO dan email reset tetap memerlukan internet.

1. Install dan jalankan Docker Desktop.
2. (Opsional) Buat file `.env` Compose dari `.env.docker.example` dan ganti `SECRET_KEY` dengan nilai acak milikmu. Tanpa file itu, Compose tetap bisa dipakai untuk lokal.
3. Di PowerShell, dari folder proyek:

   ```powershell
   docker compose up --build -d
   docker compose exec backend python manage.py createsuperuser
   ```

   Masukkan username `superadmin` (atau username pilihanmu), email, dan password pada prompt. Password tidak disimpan di file konfigurasi.
4. Buka `http://localhost:5173` dan pilih **Local Account**. Backend hanya diakses dari jaringan internal Docker, jadi tidak berebut port host `8000`.

Database disimpan pada volume Docker `face_data` dan media pada `face_media`, jadi data bertahan setelah container restart. `docker compose down` menghentikan aplikasi tanpa menghapus volume. Jangan jalankan `docker compose down -v` jika ingin mempertahankan data.

Untuk menyalakan kembali: `docker compose up -d`. Untuk melihat log: `docker compose logs -f`.
