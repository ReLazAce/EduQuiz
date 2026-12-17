# 🎓 EduQuiz
  
  Dibuat menggunakan Python, Flask, SQLite, HTML, dan JavaScript.
</p>

---
## 👥 Project Team

| No. | Nama Anggota | NIM |
|:---:|---|---|
| 01 | Khairin Naswa Dewiki | 25091397041 |
| 02 | Muhammad Alfaras Aditya Rizky | 25091397065 |
| 03 | Vanhan Rheda Wardana | 25091397071 |

## 💙 About EduQuiz

**EduQuiz** merupakan website kuis edukasi interaktif yang dirancang untuk membantu pengguna menguji dan meningkatkan pengetahuan melalui berbagai kategori pertanyaan.

Dengan tampilan yang sederhana, modern, dan mudah digunakan, EduQuiz menghadirkan pengalaman belajar yang lebih menarik melalui kuis interaktif.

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
- **JavaScript** — Interaksi pada halaman website.

---

## 🧩 Object-Oriented Programming

EduQuiz menerapkan konsep Object-Oriented Programming (OOP) sebagai bagian utama dari pengembangan aplikasinya.

| Konsep OOP | Penerapan |
|---|---|
| Encapsulation | Melindungi atribut melalui pengaturan akses dan getter/setter. |
| Inheritance | Kelas `PilihanGanda` dan `BenarSalah` mewarisi kelas `Soal`. |
| Polymorphism | Kedua subclass memiliki implementasi metode `tampilkan_soal()` yang berbeda. |
| Abstraction | Kelas `Soal` dijadikan abstract class menggunakan `ABC` dan `@abstractmethod`, sehingga kelas turunannya wajib mengimplementasikan metode `tampilkan_soal()`. |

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
