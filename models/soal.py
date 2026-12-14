class Soal:
    """Kelas induk untuk seluruh tipe soal EduQuiz.

    Encapsulation: atribut disimpan sebagai atribut privat (__...).
    Data diakses melalui getter/setter agar validasi terpusat.
    """
    def __init__(self, pertanyaan, opsi, jawaban_benar, pembahasan, jenis):
        self.__pertanyaan = pertanyaan
        self.__opsi = opsi
        self.__jawaban_benar = jawaban_benar
        self.__pembahasan = pembahasan
        self.__jenis = jenis

    def get_pertanyaan(self):
        return self.__pertanyaan

    def set_pertanyaan(self, nilai):
        if not nilai or not nilai.strip():
            raise ValueError("Pertanyaan tidak boleh kosong.")
        self.__pertanyaan = nilai.strip()

    def get_opsi(self):
        return list(self.__opsi)

    def get_jawaban_benar(self):
        return self.__jawaban_benar

    def get_pembahasan(self):
        return self.__pembahasan

    def get_jenis(self):
        return self.__jenis

    def periksa_jawaban(self, jawaban):
        return str(jawaban).strip().casefold() == self.__jawaban_benar.strip().casefold()

    def tampilkan_soal(self):
        """Metode dasar; di-override oleh kelas turunan (polymorphism)."""
        raise NotImplementedError("Kelas turunan harus mengimplementasikan tampilkan_soal().")
