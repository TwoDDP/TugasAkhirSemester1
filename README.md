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

Hasil: Survei Pengguna

- **Responden (n):** 22 orang (19 mahasiswa angkatan 2026, 2 angkatan 2025, 1 angkatan 2023 atau sebelumnya)

| Temuan | Hasil |
|---|---|
| Pernah kehilangan barang di kampus dalam 1 tahun terakhir | **14 dari 22 (64%)** |
| Pernah menemukan barang milik orang lain | **15 dari 22 (68%)** |
| Setuju bahwa info barang hilang di grup chat mudah tenggelam (skor 4 sampai 5) | **16 dari 22 (73%)**, rata-rata 4,09 dari 5 |
| Tertarik memakai website seperti ini (skor 4 sampai 5) | **17 dari 22 (77%)**, rata-rata 4,32 dari 5 |
| Pasti atau mungkin memakai saat kehilangan atau menemukan barang | **21 dari 22 (95%)** |

### Masalah yang dialami

**Barang yang hilang kembali?** (dari 14 yang pernah kehilangan)

| Hasil | Jumlah | Persen |
|---|---|---|
| Kembali seluruhnya | 5 | 36% |
| Kembali sebagian | 5 | 36% |
| Tidak kembali | 3 | 21% |
| Belum tahu | 1 | 7% |

Hanya sekitar sepertiga barang yang kembali utuh. Kesulitan mencari barang dinilai **3,79 dari 5** (9 dari 14 responden memberi skor 4 sampai 5).

**Cara mencari barang yang hilang** (boleh pilih lebih dari satu, n = 14)

| Cara | Jumlah | Persen |
|---|---|---|
| Bertanya ke satpam atau petugas | 9 | 64% |
| Mencari sendiri di sekitar kampus | 9 | 64% |
| Bertanya langsung ke teman | 5 | 36% |
| Memposting di grup chat angkatan atau kelas | 4 | 29% |
| Tidak melakukan apa-apa | 2 | 14% |

**Yang dilakukan saat menemukan barang orang lain** (boleh pilih lebih dari satu, n = 15)

| Tindakan | Jumlah | Persen |
|---|---|---|
| Dititipkan ke satpam atau petugas | 11 | 73% |
| Diposting di grup chat | 7 | 47% |
| Dibiarkan di tempatnya | 6 | 40% |
| Dicari pemiliknya langsung | 2 | 13% |

Penemu dan pemilik belum punya satu tempat bertemu: 40% penemu membiarkan barangnya, dan pencarian bergantung pada satpam dan grup chat.

**Jenis barang yang pernah hilang** (n = 14)

| Barang | Jumlah |
|---|---|
| Alat tulis atau buku | 7 |
| Flashdisk, charger, earphone, atau elektronik kecil | 6 |
| Tumbler atau botol minum | 4 |
| KTM atau kartu lainnya | 4 |
| Tas atau dompet | 3 |
| Jaket atau pakaian | 2 |
| Lainnya (kacamata, gantungan kunci, tempat pensil) | 3 |

### Fitur yang paling dibutuhkan

Responden memilih maksimal 3 fitur (n = 22).

| Fitur | Dipilih | Persen |
|---|---|---|
| Lapor barang hilang atau temuan lengkap dengan foto | 18 | 82% |
| Menghubungi pelapor langsung lewat WhatsApp, LINE, atau Instagram | 15 | 68% |
| Pencarian dan filter kategori | 13 | 59% |
| Penanda "Sudah Dikembalikan" | 7 | 32% |
| Kolom komentar untuk info tambahan | 5 | 23% |
| Notifikasi saat ada barang yang cocok | 4 | 18% |
| Login dengan akun SSO UI (hanya civitas) | 1 | 5% |

### Keraguan pengguna

Responden boleh memilih lebih dari satu (n = 22).

| Keraguan | Dipilih | Persen |
|---|---|---|
| Takut ada klaim palsu dari bukan pemilik | 16 | 73% |
| Khawatir sepi dan tidak ada yang memakai | 8 | 36% |
| Terlalu repot mengisi form | 8 | 36% |
| Nomor kontak terlihat orang lain | 7 | 32% |
| Tidak ada keraguan | 2 | 9% |

Dua responden menulis keraguan lain: belum tahu efektivitasnya, dan usaha membuat laporan dibandingkan mencari sendiri.

### Saran dari responden

Dirangkum dari kolom saran:

- **Privasi dan keamanan data:** data krusial harus dirahasiakan dari pihak yang tidak berkepentingan dan dijaga dengan bertanggung jawab.
- **Alur yang sederhana:** form mudah diisi dan tidak banyak kriteria.
- **Kategori yang cepat diakses**, berdasarkan jenis barang.
- **Tampilan (UI/UX)** diharapkan lebih natural.
- **Tempat khusus untuk menemukan barang**, supaya tidak selalu perlu menghubungi penemunya.

### Dampak pada rancangan

| Temuan | Respons di website |
|---|---|
| Info mudah tenggelam di grup chat | Satu halaman beranda berisi semua laporan terbaru |
| Laporan dengan foto paling dibutuhkan (82%) | Form laporan dengan unggah foto |
| Kontak langsung dibutuhkan (68%) | Tombol hubungi lewat WhatsApp, LINE, atau Instagram |
| Pencarian dan kategori (59%) | Kolom cari dan filter kategori di beranda |
| Takut klaim palsu dan kontak terlihat orang lain | Kontak hanya terlihat oleh civitas yang login SSO |
| Form terlalu repot | Form ringkas: foto opsional dan deskripsi pendek |
| Perlu tahu barang sudah kembali | Penanda "Sudah Dikembalikan" |
| Info tambahan dari orang lain | Kolom komentar di halaman detail |

Notifikasi saat ada barang yang cocok (18%) menjadi kandidat pengembangan lanjutan.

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
