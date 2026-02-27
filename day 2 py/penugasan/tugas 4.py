from abc import ABC, abstractmethod
import math

# Kelas Induk (Abstract Base Class)
class BangunDatar(ABC):
    @abstractmethod
    def hitung_luas(self):
        pass


# Kelas Persegi
class Persegi(BangunDatar):
    def __init__(self, sisi):
        self.sisi = sisi

    def hitung_luas(self):
        return self.sisi ** 2


# Kelas Persegi Panjang
class PersegiPanjang(BangunDatar):
    def __init__(self, panjang, lebar):
        self.panjang = panjang
        self.lebar = lebar

    def hitung_luas(self):
        return self.panjang * self.lebar


# Kelas Lingkaran
class Lingkaran(BangunDatar):
    def __init__(self, jari_jari):
        self.jari_jari = jari_jari

    def hitung_luas(self):
        return math.pi * self.jari_jari ** 2


# Kelas Segitiga
class Segitiga(BangunDatar):
    def __init__(self, alas, tinggi):
        self.alas = alas
        self.tinggi = tinggi

    def hitung_luas(self):
        return 0.5 * self.alas * self.tinggi


# Program Utama
if __name__ == "__main__":
    daftar_bangun = [
        Persegi(4),
        PersegiPanjang(5, 3),
        Lingkaran(7),
        Segitiga(6, 4)
    ]

    for bangun in daftar_bangun:
        print(f"Luas {bangun.__class__.__name__} = {bangun.hitung_luas():.2f}")