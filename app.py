from flask import Flask, render_template, request, redirect, url_for, session, flash
from database import init_db, get_questions, save_result, get_history, get_result
from models.pilihan_ganda import PilihanGanda
from models.benar_salah import BenarSalah
from models.kuis import Kuis
from models.pengguna import Pengguna

app = Flask(__name__)
app.secret_key = "eduquiz-local-secret-key"
init_db()

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        nama = request.form.get("nama", "").strip()
        if not nama:
            flash("Nama tidak boleh kosong.")
            return redirect(url_for("index"))
        # Encapsulation: data pengguna dikelola melalui objek Pengguna.
        pengguna = Pengguna(nama)
        session["nama"] = pengguna.get_nama()
        return redirect(url_for("pilih_kuis"))
    return render_template("index.html")

@app.route("/pilih", methods=["GET", "POST"])
def pilih_kuis():
    if "nama" not in session:
        return redirect(url_for("index"))
    categories = ["Umum", "Sains", "Teknologi", "Matematika", "Sejarah"]
    if request.method == "POST":
        kategori = request.form.get("kategori", "")
        tingkat = request.form.get("tingkat", "")
        if kategori not in categories or tingkat not in ["easy", "medium", "hard"]:
            flash("Pilih kategori dan tingkat kesulitan yang tersedia.")
            return redirect(url_for("pilih_kuis"))
        rows = get_questions(kategori, tingkat)
        if not rows:
            flash("Belum ada soal untuk pilihan tersebut.")
            return redirect(url_for("pilih_kuis"))
        # Factory sederhana: memilih subclass berdasarkan jenis soal dari database.
        soal_objects = []
        for row in rows:
            if row["jenis"] == "pilihan_ganda":
                soal_objects.append(PilihanGanda.from_row(row))
            else:
                soal_objects.append(BenarSalah.from_row(row))
        kuis = Kuis(soal_objects)
        session["quiz"] = kuis.to_session()
        session["kategori"] = kategori
        session["tingkat"] = tingkat
        session["jawaban"] = {}
        session["mulai"] = True
        return redirect(url_for("kerjakan", nomor=0))
    return render_template("pilih.html", categories=categories)

@app.route("/kuis/<int:nomor>", methods=["GET", "POST"])
def kerjakan(nomor):
    quiz_data = session.get("quiz")
    if not quiz_data:
        return redirect(url_for("pilih_kuis"))
    kuis = Kuis.from_session(quiz_data)
    if nomor < 0 or nomor >= kuis.jumlah_soal():
        return redirect(url_for("hasil"))
    if request.method == "POST":
        jawaban = request.form.get("jawaban", "")
        jawaban_map = dict(session.get("jawaban", {}))
        jawaban_map[str(nomor)] = jawaban
        session["jawaban"] = jawaban_map
        if request.form.get("timeout") == "1" and not jawaban:
            jawaban_map[str(nomor)] = ""
            session["jawaban"] = jawaban_map
        if nomor + 1 < kuis.jumlah_soal():
            return redirect(url_for("kerjakan", nomor=nomor + 1))
        return redirect(url_for("hasil"))
    soal = kuis.get_soal(nomor)
    return render_template("kuis.html", soal=soal.tampilkan_soal(),
                           nomor=nomor, total=kuis.jumlah_soal(),
                           seconds=25 if session.get("tingkat") == "easy" else 20 if session.get("tingkat") == "medium" else 15)

@app.route("/hasil")
def hasil():
    quiz_data = session.get("quiz")
    if not quiz_data:
        return redirect(url_for("pilih_kuis"))
    kuis = Kuis.from_session(quiz_data)
    answers = session.get("jawaban", {})
    score, correct = kuis.hitung_nilai(answers)
    result_id = session.get("result_id")
    if not result_id:
        result_id = save_result(session.get("nama", "Pengguna"), session.get("kategori", ""),
                                session.get("tingkat", ""), score, correct, kuis.jumlah_soal())
        session["result_id"] = result_id
    return render_template("hasil.html", nama=session.get("nama"), score=score,
                           correct=correct, total=kuis.jumlah_soal(), result_id=result_id)

@app.route("/pembahasan")
def pembahasan():
    quiz_data = session.get("quiz")
    if not quiz_data:
        return redirect(url_for("pilih_kuis"))
    kuis = Kuis.from_session(quiz_data)
    answers = session.get("jawaban", {})
    details = []
    for i, soal in enumerate(kuis.get_semua_soal()):
        data = soal.tampilkan_soal()
        user_answer = answers.get(str(i), "")
        data["jawaban_pengguna"] = user_answer or "Tidak dijawab"
        data["benar"] = soal.periksa_jawaban(user_answer)
        data["jawaban_benar"] = soal.get_jawaban_benar()
        data["pembahasan"] = soal.get_pembahasan()
        details.append(data)
    return render_template("pembahasan.html", details=details)

@app.route("/riwayat")
def riwayat():
    return render_template("riwayat.html", history=get_history())

@app.route("/hasil/<int:result_id>")
def detail_hasil(result_id):
    result = get_result(result_id)
    if not result:
        flash("Data hasil tidak ditemukan.")
        return redirect(url_for("riwayat"))
    return render_template("detail_hasil.html", result=result)

@app.route("/ulangi")
def ulangi():
    for key in ["quiz", "jawaban", "kategori", "tingkat", "result_id", "mulai"]:
        session.pop(key, None)
    return redirect(url_for("pilih_kuis"))

if __name__ == "__main__":
    app.run(debug=True)
