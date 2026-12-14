class Kuis:
    """Mengelola kumpulan soal; pemanggilan tampilkan_soal bersifat polymorphic."""
    def __init__(self, daftar_soal):
        self.__daftar_soal = list(daftar_soal)

    def jumlah_soal(self):
        return len(self.__daftar_soal)

    def get_soal(self, indeks):
        return self.__daftar_soal[indeks]

    def get_semua_soal(self):
        return list(self.__daftar_soal)

    def hitung_nilai(self, jawaban):
        benar = sum(1 for i, soal in enumerate(self.__daftar_soal)
                    if soal.periksa_jawaban(jawaban.get(str(i), "")))
        nilai = round((benar / len(self.__daftar_soal)) * 100) if self.__daftar_soal else 0
        return nilai, benar

    def to_session(self):
        # Serialisasi sederhana agar kumpulan soal dapat disimpan dalam Flask session.
        return [{"jenis": s.get_jenis(), "pertanyaan": s.get_pertanyaan(),
                 "opsi": s.get_opsi(), "jawaban": s.get_jawaban_benar(),
                 "pembahasan": s.get_pembahasan()} for s in self.__daftar_soal]

    @classmethod
    def from_session(cls, data):
        from .pilihan_ganda import PilihanGanda
        from .benar_salah import BenarSalah
        soal = []
        for item in data:
            if item["jenis"] == "pilihan_ganda":
                soal.append(PilihanGanda(item["pertanyaan"], item["opsi"], item["jawaban"], item["pembahasan"]))
            else:
                soal.append(BenarSalah(item["pertanyaan"], item["jawaban"], item["pembahasan"]))
        return cls(soal)
