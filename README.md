# EduQuiz — Aplikasi Kuis Edukasi Interaktif

EduQuiz adalah aplikasi web kuis edukasi yang dibuat menggunakan Python Flask, SQLite, HTML, CSS, dan JavaScript. Antarmuka memakai gaya biru-putih yang terinspirasi dari materi presentasi.

## Fitur
- Memasukkan nama pengguna.
- Memilih kategori: Umum, Sains, Teknologi, Matematika, Sejarah.
- Memilih tingkat kesulitan: Easy, Medium, Hard.
- Soal pilihan ganda dan benar/salah.
- Timer per pertanyaan (25/20/15 detik berdasarkan tingkat kesulitan).
- Nilai dihitung otomatis.
- Pembahasan jawaban setelah kuis.
- Riwayat nilai tersimpan di SQLite.

## Menjalankan di Windows
1. Ekstrak ZIP.
2. Buka folder `EduQuiz` di VS Code.
3. Buka Terminal di VS Code.
4. Buat virtual environment:
   ```bash
   py -m venv .venv
   ```
5. Aktifkan:
   ```bash
   .venv\Scripts\activate
   ```
6. Instal Flask:
   ```bash
   pip install -r requirements.txt
   ```
7. Jalankan:
   ```bash
   python app.py
   ```
8. Buka browser: `http://127.0.0.1:5000`

Database `eduquiz.db` dibuat otomatis saat aplikasi pertama kali dijalankan dan diisi dengan contoh soal.

## Struktur folder
```text
EduQuiz/
├── app.py
├── database.py
├── eduquiz.db              # dibuat otomatis saat dijalankan
├── models/
│   ├── __init__.py
│   ├── soal.py
│   ├── pilihan_ganda.py
│   ├── benar_salah.py
│   ├── kuis.py
│   └── pengguna.py
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── pilih.html
│   ├── kuis.html
│   ├── hasil.html
│   ├── pembahasan.html
│   ├── riwayat.html
│   └── detail_hasil.html
├── static/
│   ├── css/style.css
│   └── js/script.js
└── requirements.txt
```

## Penerapan OOP untuk diperiksa
- **Encapsulation:** `models/soal.py` dan `models/pengguna.py` menyimpan atribut sebagai privat (`__...`) dan menyediakan getter/setter.
- **Inheritance:** `PilihanGanda` dan `BenarSalah` mewarisi kelas induk `Soal`.
- **Polymorphism:** kedua kelas turunan meng-override `tampilkan_soal()` dengan representasi jenis soal masing-masing. `Kuis` mengelola objek dari kedua kelas tersebut melalui metode yang sama.
- Buka file `models/` untuk memeriksa implementasi OOP secara langsung.

## Catatan
- Soal awal merupakan data contoh yang ditanam otomatis agar website dapat langsung dicoba.
- Timer berjalan pada sisi browser. Untuk penggunaan produksi, timer perlu divalidasi kembali di server.
- Ini merupakan versi awal yang dapat dijalankan secara lokal untuk demonstrasi dan pemeriksaan kode UAS.
