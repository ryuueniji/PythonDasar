# Class Induk
class Kendaraan:
    def __init__(self, merk, tahun):
        self.merk = merk
        self.tahun = tahun

    def info(self):
        print("Merk  :", self.merk)
        print("Tahun :", self.tahun)


# Class Turunan Mobil
class Mobil(Kendaraan):
    def __init__(self, merk, tahun, jumlah_pintu):
        super().__init__(merk, tahun)
        self.jumlah_pintu = jumlah_pintu

    def info(self):
        super().info()
        print("Jumlah Pintu :", self.jumlah_pintu)
        print("-" * 25)


# Class Turunan Motor
class Motor(Kendaraan):
    def __init__(self, merk, tahun, jenis):
        super().__init__(merk, tahun)
        self.jenis = jenis

    def info(self):
        super().info()
        print("Jenis :", self.jenis)
        print("-" * 25)


# Data sudah langsung diinput dalam program
mobil1 = Mobil("Toyota", 2022, 4)
motor1 = Motor("Honda", 2021, "Sport")

# Menampilkan informasi
mobil1.info()
motor1.info()