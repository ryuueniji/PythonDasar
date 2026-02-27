# Membuat Class
class Siswa:
    def __init__(self, nama, nis, nilai):
        self.nama = nama
        self.nis = nis
        self.nilai = nilai

    def tampilkan_data(self):
        print("Nama  :", self.nama)
        print("NIS   :", self.nis)
        print("Nilai :", self.nilai)
        print("-" * 25)


# Data sudah langsung diinput di dalam program
siswa1 = Siswa("Andi", "101", 85)
siswa2 = Siswa("Budi", "102", 90)
siswa3 = Siswa("Citra", "103", 78)

# Menampilkan data
siswa1.tampilkan_data()
siswa2.tampilkan_data()
siswa3.tampilkan_data()