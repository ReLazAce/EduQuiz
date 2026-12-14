from .soal import Soal

class PilihanGanda(Soal):
    """Inheritance: PilihanGanda mewarisi data dan perilaku dasar dari Soal."""
    @classmethod
    def from_row(cls, row):
        return cls(row["pertanyaan"], row["opsi"].split("|"),
                   row["jawaban_benar"], row["pembahasan"])

    def __init__(self, pertanyaan, opsi, jawaban_benar, pembahasan):
        super().__init__(pertanyaan, opsi, jawaban_benar, pembahasan, "pilihan_ganda")

    def tampilkan_soal(self):
        # Polymorphism: bentuk data soal pilihan ganda berbeda dari BenarSalah.
        return {"jenis": self.get_jenis(), "pertanyaan": self.get_pertanyaan(),
                "opsi": self.get_opsi()}
