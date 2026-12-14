from .soal import Soal

class BenarSalah(Soal):
    """Inheritance: BenarSalah juga merupakan turunan dari Soal."""
    @classmethod
    def from_row(cls, row):
        return cls(row["pertanyaan"], row["jawaban_benar"], row["pembahasan"])

    def __init__(self, pertanyaan, jawaban_benar, pembahasan):
        super().__init__(pertanyaan, ["Benar", "Salah"], jawaban_benar, pembahasan, "benar_salah")

    def tampilkan_soal(self):
        # Polymorphism: override metode yang sama dengan representasi benar/salah.
        return {"jenis": self.get_jenis(), "pertanyaan": self.get_pertanyaan(),
                "opsi": self.get_opsi()}
