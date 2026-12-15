# 🎓 EduQuiz
### _Belajar Lebih Seru, Uji Pengetahuanmu!_

<p align="center">
  **An Interactive Educational Quiz Website**
  
  Dibuat menggunakan Python, Flask, SQLite, HTML, CSS, dan JavaScript.
</p>

---

## 💙 About EduQuiz

**EduQuiz** merupakan website kuis edukasi interaktif yang dirancang untuk membantu pengguna menguji dan meningkatkan pengetahuan melalui berbagai kategori pertanyaan.

Dengan tampilan yang sederhana, modern, dan mudah digunakan, EduQuiz menghadirkan pengalaman belajar yang lebih menarik melalui kuis interaktif.

> _Learn something new. Challenge yourself. Be better every day!_

---

## ✨ Key Features

| Fitur | Deskripsi |
|---|---|
| 👤 User Identity | Memasukkan nama pengguna sebelum memulai kuis. |
| 📚 Categories | Memilih kategori pertanyaan. |
| 🎯 Difficulty | Memilih tingkat Easy, Medium, atau Hard. |
| 📝 Interactive Quiz | Mengerjakan soal pilihan ganda dan benar/salah. |
| ⏱️ Timer | Mengatur waktu pengerjaan pertanyaan. |
| 🧮 Auto Scoring | Menghitung nilai secara otomatis. |
| 💡 Answer Discussion | Menampilkan pembahasan jawaban. |
| 📊 Score History | Menyimpan dan melihat riwayat nilai. |

---

## 🛠️ Built With

Teknologi yang digunakan dalam pengembangan EduQuiz:

- **Python** — Bahasa pemrograman utama.
- **Flask** — Framework untuk backend website.
- **SQLite** — Database untuk menyimpan data kuis dan riwayat nilai.
- **HTML** — Struktur halaman website.
- **CSS** — Desain dan tampilan antarmuka.
- **JavaScript** — Interaksi pada halaman website.

---

## 🧩 Object-Oriented Programming

EduQuiz menerapkan konsep Object-Oriented Programming (OOP) sebagai bagian utama dari pengembangan aplikasinya.

| Konsep OOP | Penerapan |
|---|---|
| Encapsulation | Melindungi atribut melalui pengaturan akses dan getter/setter. |
| Inheritance | Kelas `PilihanGanda` dan `BenarSalah` mewarisi kelas `Soal`. |
| Polymorphism | Kedua subclass memiliki implementasi metode `tampilkan_soal()` yang berbeda. |

### Class Overview

```text
              Soal
                |
        ┌───────┴────────┐
        |                |
  PilihanGanda       BenarSalah
```

Konsep tersebut digunakan agar kode lebih terstruktur, mudah dikembangkan, dan dapat digunakan kembali.

---

## 📁 Project Structure

```text
EduQuiz/
│
├── app.py
├── database.py
├── requirements.txt
│
├── models/
│   ├── soal.py
│   ├── pilihan_ganda.py
│   ├── benar_salah.py
│   ├── kuis.py
│   ├── pengguna.py
│   └── hasil_kuis.py
│
├── templates/
│   ├── index.html
│   ├── kuis.html
│   ├── hasil.html
│   └── riwayat.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
│
└── README.md
```

---

## 🚀 Installation Guide

Ikuti langkah berikut untuk menjalankan EduQuiz di komputer.

### 1. Clone atau Download Project

Download project EduQuiz dan ekstrak foldernya.

### 2. Open Project

Buka folder EduQuiz menggunakan Visual Studio Code.

### 3. Create Virtual Environment

```bash
py -m venv .venv
```

Aktifkan virtual environment:

```powershell
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run Application

```bash
python app.py
```

### 6. Open Website

Buka browser dan kunjungi:

```text
http://127.0.0.1:5000
```

🎉 **EduQuiz is ready to use!**

---

## 🎮 How to Use

1. Buka halaman utama EduQuiz.
2. Masukkan nama pengguna.
3. Pilih kategori kuis.
4. Tentukan tingkat kesulitan.
5. Mulai menjawab pertanyaan.
6. Selesaikan kuis sebelum waktu habis.
7. Lihat hasil dan pembahasan.
8. Periksa riwayat nilai.

---

## 🖼️ Application Preview

Tambahkan screenshot website pada bagian ini agar dokumentasi lebih menarik.

| Halaman Utama | Halaman Kuis |
|---|---|
| Tambahkan screenshot halaman utama | Tambahkan screenshot halaman kuis |

| Halaman Hasil | Riwayat Nilai |
|---|---|
| Tambahkan screenshot hasil kuis | Tambahkan screenshot riwayat nilai |

---

## 🎯 Project Objectives

EduQuiz dikembangkan untuk:

- Mengimplementasikan konsep OOP dalam aplikasi nyata.
- Mengembangkan aplikasi berbasis Python.
- Menggunakan database SQLite untuk penyimpanan data.
- Menciptakan media pembelajaran yang interaktif.
- Mempermudah pengguna dalam menguji pengetahuan.

---

## 👨‍💻 Development Information

| Informasi | Keterangan |
|---|---|
| Project Name | EduQuiz |
| Project Type | Educational Quiz Website |
| Programming Language | Python |
| Framework | Flask |
| Database | SQLite |
| Development Tool | Visual Studio Code |
| Diagram Tool | Draw.io |

---

## 💙 Final Words

Terima kasih telah menggunakan **EduQuiz**!

Semoga aplikasi ini dapat memberikan pengalaman belajar yang lebih menyenangkan dan membantu meningkatkan pengetahuan melalui kuis interaktif.

<p align="center">
  **EDUQUIZ — LEARN • PLAY • IMPROVE**
  
  _Made with 💙 for Education_
</p>
