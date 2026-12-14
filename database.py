import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("eduquiz.db")

SAMPLE_QUESTIONS = [
("Umum","easy","pilihan_ganda","Apa warna bendera Indonesia?","Merah dan putih|Merah dan biru|Putih dan biru|Kuning dan hijau","Merah dan putih","Bendera Indonesia terdiri dari dua warna, yaitu merah di bagian atas dan putih di bagian bawah."),
("Umum","easy","benar_salah","Matahari terbit dari arah timur.","Benar|Salah","Benar","Karena rotasi bumi, matahari tampak terbit dari arah timur."),
("Umum","medium","pilihan_ganda","Benua terbesar di dunia adalah ...","Afrika|Asia|Eropa|Australia","Asia","Asia merupakan benua terluas di dunia."),
("Umum","hard","benar_salah","Semua mamalia berkembang biak dengan bertelur.","Benar|Salah","Salah","Sebagian besar mamalia melahirkan; monotremata merupakan pengecualian."),
("Sains","easy","pilihan_ganda","Planet yang dikenal sebagai planet merah adalah ...","Venus|Mars|Jupiter|Merkurius","Mars","Mars tampak kemerahan karena kandungan oksida besi pada permukaannya."),
("Sains","easy","benar_salah","Air memiliki rumus kimia H₂O.","Benar|Salah","Benar","Satu molekul air tersusun dari dua atom hidrogen dan satu atom oksigen."),
("Sains","medium","pilihan_ganda","Organ tubuh yang memompa darah adalah ...","Paru-paru|Hati|Jantung|Ginjal","Jantung","Jantung memompa darah ke seluruh tubuh melalui sistem peredaran darah."),
("Sains","hard","benar_salah","Kecepatan cahaya di ruang hampa lebih rendah daripada kecepatan suara di udara.","Benar|Salah","Salah","Kecepatan cahaya di ruang hampa jauh lebih tinggi daripada kecepatan suara di udara."),
("Teknologi","easy","pilihan_ganda","Kepanjangan CPU adalah ...","Central Processing Unit|Computer Personal Unit|Central Program Utility|Control Processing User","Central Processing Unit","CPU adalah unit pemrosesan utama pada komputer."),
("Teknologi","easy","benar_salah","Keyboard termasuk perangkat input.","Benar|Salah","Benar","Keyboard digunakan untuk memasukkan teks dan perintah ke komputer."),
("Teknologi","medium","pilihan_ganda","Bahasa yang umum digunakan untuk pengembangan web sisi server adalah ...","HTML|CSS|Python|JPEG","Python","Python dapat digunakan di sisi server, misalnya dengan framework Flask."),
("Teknologi","hard","benar_salah","SQLite membutuhkan server database terpisah agar dapat digunakan.","Benar|Salah","Salah","SQLite merupakan database embedded yang tersimpan dalam satu file."),
("Matematika","easy","pilihan_ganda","Hasil dari 8 × 7 adalah ...","54|56|64|48","56","Delapan dikali tujuh sama dengan lima puluh enam."),
("Matematika","easy","benar_salah","Bilangan 15 merupakan bilangan ganjil.","Benar|Salah","Benar","Bilangan ganjil tidak habis dibagi dua."),
("Matematika","medium","pilihan_ganda","Nilai dari 12² adalah ...","124|144|122|164","144","12 kuadrat berarti 12 dikalikan 12, hasilnya 144."),
("Matematika","hard","benar_salah","Jumlah sudut dalam sebuah segitiga adalah 180 derajat pada geometri Euclid.","Benar|Salah","Benar","Dalam geometri Euclid, jumlah ketiga sudut segitiga adalah 180 derajat."),
("Sejarah","easy","pilihan_ganda","Proklamasi Kemerdekaan Indonesia dibacakan pada tanggal ...","17 Agustus 1945|10 November 1945|1 Juni 1945|20 Mei 1908","17 Agustus 1945","Indonesia memproklamasikan kemerdekaan pada 17 Agustus 1945."),
("Sejarah","easy","benar_salah","R.A. Kartini dikenal sebagai tokoh emansipasi perempuan Indonesia.","Benar|Salah","Benar","Kartini dikenal melalui gagasan dan perjuangannya untuk pendidikan perempuan."),
("Sejarah","medium","pilihan_ganda","Organisasi Budi Utomo berdiri pada tahun ...","1908|1928|1945|1950","1908","Budi Utomo didirikan pada 20 Mei 1908."),
("Sejarah","hard","benar_salah","Sumpah Pemuda diikrarkan pada tahun 1928.","Benar|Salah","Benar","Kongres Pemuda II menghasilkan ikrar Sumpah Pemuda pada 28 Oktober 1928.")
]

def connect():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with connect() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS soal (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            kategori TEXT NOT NULL, tingkat TEXT NOT NULL, jenis TEXT NOT NULL,
            pertanyaan TEXT NOT NULL, opsi TEXT NOT NULL,
            jawaban_benar TEXT NOT NULL, pembahasan TEXT NOT NULL)""")
        conn.execute("""CREATE TABLE IF NOT EXISTS hasil (
            id INTEGER PRIMARY KEY AUTOINCREMENT, nama TEXT NOT NULL,
            kategori TEXT NOT NULL, tingkat TEXT NOT NULL, nilai INTEGER NOT NULL,
            benar INTEGER NOT NULL, total INTEGER NOT NULL,
            dibuat_pada TEXT DEFAULT CURRENT_TIMESTAMP)""")
        count = conn.execute("SELECT COUNT(*) FROM soal").fetchone()[0]
        if count == 0:
            conn.executemany("""INSERT INTO soal
                (kategori,tingkat,jenis,pertanyaan,opsi,jawaban_benar,pembahasan)
                VALUES (?,?,?,?,?,?,?)""", SAMPLE_QUESTIONS)

def get_questions(kategori, tingkat):
    with connect() as conn:
        rows = conn.execute("SELECT * FROM soal WHERE kategori=? AND tingkat=? ORDER BY RANDOM() LIMIT 5",
                            (kategori, tingkat)).fetchall()
        return [dict(r) for r in rows]

def save_result(nama, kategori, tingkat, nilai, benar, total):
    with connect() as conn:
        cur = conn.execute("INSERT INTO hasil (nama,kategori,tingkat,nilai,benar,total) VALUES (?,?,?,?,?,?)",
                           (nama,kategori,tingkat,nilai,benar,total))
        return cur.lastrowid

def get_history():
    with connect() as conn:
        return [dict(r) for r in conn.execute("SELECT * FROM hasil ORDER BY id DESC LIMIT 100").fetchall()]

def get_result(result_id):
    with connect() as conn:
        row = conn.execute("SELECT * FROM hasil WHERE id=?", (result_id,)).fetchone()
        return dict(row) if row else None
