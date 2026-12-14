class Pengguna:
    """Mewakili pengguna yang mengikuti kuis."""
    def __init__(self, nama):
        self.__nama = ""
        self.set_nama(nama)

    def get_nama(self):
        return self.__nama

    def set_nama(self, nama):
        nama = str(nama).strip()
        if not nama:
            raise ValueError("Nama tidak boleh kosong.")
        self.__nama = nama[:60]
