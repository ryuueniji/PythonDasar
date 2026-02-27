import math

# ========================
# FUNGSI TABUNG
# ========================
def hitung_volume_tabung(jari_jari, tinggi):
    volume = math.pi * (jari_jari ** 2) * tinggi
    return volume


# ========================
# FUNGSI BALOK
# ========================
def hitung_volume_balok(panjang, lebar, tinggi):
    volume = panjang * lebar * tinggi
    return volume


# ========================
# DATA ANGKA (SUDAH DITENTUKAN)
# ========================

# Tabung (r = 7, t = 10)
volume_tabung = hitung_volume_tabung(7, 10)

# Balok (p = 8, l = 5, t = 4)
volume_balok = hitung_volume_balok(8, 5, 4)


# ========================
# OUTPUT
# ========================

print("=== TABUNG ===")
print("Volume:", volume_tabung)

print("\n=== BALOK ===")
print("Volume:", volume_balok)