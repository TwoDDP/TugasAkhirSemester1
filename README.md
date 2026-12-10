# Website

Website Lost & Found untuk mahasiswa Fasilkom UI.

> Dasar - Dasar Pemrograman 1 - Final Project
---

## 1. Kelompok 2 (Kode Asdos:ZAYN)

| Nama | NPM | Role | Tanggung jawab |
| :--- | :--- | :--- | :--- |
| Siti Kayla Dhiya Muthia | 2606860201 | Frontend 1 | Merancang dan mengimplementasikan kerangka antarmuka utama (`base.html`), halaman beranda (`index.html`), halaman autentikasi (`login.html`), halaman profil pengguna (`profile.html`), serta integrasi data dinamis pada tampilan kartu barang dan filter kategori. |
| Wong, Athena | 2606806950 | Frontend 2 | Merancang dan mengimplementasikan halaman formulir pelaporan barang hilang/temuan (`form.html`), halaman detail barang (`detail.html`), komponen kolom komentar, serta integrasi unggah foto dan tombol penanda status pengembalian barang. |
| Yusuf Ammar Maulana | 2606888603 | Backend | Merancang skema database (`models.py`), logika bisnis dan *routing* URL (`views.py`, `urls.py`, `forms.py`), pengelolaan unggah file media (`MEDIA_URL`), serta integrasi autentikasi SSO UI (`django-cas-ng`) dan pemetaan profil civitas akademika. |

BarangSiapa? — Platform Lost & Found Fasilkom UI

**BarangSiapa?** adalah aplikasi berbasis web yang dirancang sebagai pusat informasi kehilangan dan penemuan barang (*lost and found*) khusus untuk civitas akademika Fakultas Ilmu Komputer Universitas Indonesia (Fasilkom UI). Proyek ini disusun untuk memenuhi **Tugas Proyek Akhir Dasar-Dasar Pemrograman 1 (DDP1)**.

---

📌 Latar Belakang & Validasi Masalah

Mahasiswa dan civitas akademika Fasilkom UI memiliki mobilitas yang tinggi di lingkungan kampus, sehingga kasus barang tertinggal atau hilang (seperti KTM, *charger*, *flashdisk*, *tumbler*, hingga alat tulis) sering terjadi. Selama ini, informasi barang hilang dan temuan masih tersebar secara tidak terpusat, mulai dari bertanya ke petugas keamanan hingga menyebarkannya di grup *chat* kelas atau angkatan, yang sering kali cepat tenggelam oleh pesan lain.

Berdasarkan survei yang kami lakukan terhadap **22 mahasiswa Fasilkom UI** lewat Gform:
* **63,6%** responden pernah kehilangan barang di lingkungan kampus dalam satu tahun terakhir
* **77,3%** responden setuju bahwa informasi barang hilang di grup *chat* sangat mudah tenggelam atau terlewat.
* **95,5%** responden menyatakan tertarik menggunakan platform *lost and found* khusus Fasilkom UI apabila tersedia.

Melalui **BarangSiapa?**, seluruh laporan barang hilang maupun barang temuan dikumpulkan dalam satu wadah terstruktur yang terintegrasi dengan akun **SSO UI**. Dengan itu, proses pencarian dan pengembalian barang menjadi lebih cepat, aman, dan terorganisir.

---

✨ Fitur Utama

1. **Autentikasi Terintegrasi SSO UI & Login Lokal**
   * Mendukung autentikasi khusus civitas akademika UI menggunakan `django-cas-ng` (SSO UI) untuk meminimalisir risiko klaim palsu.
   * Otomatis memetakan data profil pengguna dari CAS (nama lengkap, NPM, peran pengguna, fakultas, serta email `@ui.ac.id`).
   * Dilengkapi halaman login lokal (`/accounts/local-login/`) untuk keperluan pengujian dan akun non-SSO.
2. **Pelaporan Barang Hilang & Temuan**
   * Pengguna dapat membuat laporan baru dengan kategori laporan (**Ditemukan** / **Dicari**), nama barang, kategori barang, lokasi kejadian, deskripsi detail, informasi kontak, serta unggahan foto barang.
3. **Beranda Dinamis, Pencarian, & Filter Kategori**
   * Menampilkan daftar laporan barang terbaru secara *real-time* beserta status dan fotonya.
   * Mendukung pencarian kata kunci dan penyaringan berdasarkan kategori barang (seperti *Elektronik*, *Alat Tulis & Buku*, *Tumbler*, *Kartu/KTM*, dll.).
4. **Halaman Detail Barang, Komentar, & Penanda Status**
   * Menampilkan informasi lengkap barang, foto, serta kontak pelapor agar pemilik/penemu dapat langsung berkomunikasi.
   * Tersedia fitur kolom komentar untuk menambahkan informasi tambahan terkait barang[cite: 2].
   * Fitur **Tandai Sudah Kembali** (*Resolve*) untuk memperbarui status barang yang telah berhasil dikembalikan kepada pemiliknya.
5. **Halaman Profil Pengguna**
   * Menampilkan identitas civitas akademika (Nama, NPM, Fakultas, Role, Email) beserta daftar riwayat laporan barang yang pernah dibuat oleh pengguna.

---

🛠️ Teknologi yang Digunakan

* **Back-End:** Python 3, Django Framework
* **Autentikasi:** `django-cas-ng` (SSO UI CAS Integration)
* **Database:** SQLite3 (Development)
* **Front-End:** HTML5, CSS3, JavaScript, Django Template Language (DTL)
* **Media Handling:** Pillow (`ImageField` untuk unggah foto barang)

---

🚀 Cara Menjalankan Proyek Secara Lokal

Ikuti langkah-langkah berikut untuk menjalankan aplikasi di komputer lokal!

1. **Clone repositori ini:**
   ```bash
   git clone <https://github.com/TwoDDP/TugasAkhirSemester1.git>
   cd TugasAkhirSemester1

2. **Buat dan aktifkan *virtual environment*:**
   * **Windows:**
     ```bash
     python -m venv env
     env\Scripts\activate
     ```
   * **macOS / Linux:**
     ```bash
     python3 -m venv env
     source env/bin/activate
     ```

3. **Install seluruh *dependencies* yang dibutuhkan:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Lakukan migrasi *database*:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Buat akun superuser (opsional, untuk akses admin & login lokal):**
   ```bash
   python manage.py createsuperuser
   ```

6. **Jalankan server lokal:**
   ```bash
   python manage.py runserver
   ```

7. **Akses aplikasi di browser:**
   * Buka [http://127.0.0.1:8000/](http://127.0.0.1:8000/) untuk halaman utama, atau
   * Buka [http://127.0.0.1:8000/accounts/local-login/](http://127.0.0.1:8000/accounts/local-login/) untuk masuk menggunakan akun lokal.