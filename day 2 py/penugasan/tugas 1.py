def hitung_rata_rata(daftar_nilai):
    return sum(daftar_nilai) / len(daftar_nilai)


# Daftar nilai sudah ditentukan
nilai = [80, 75, 90, 85, 70]

rata_rata = hitung_rata_rata(nilai)

print("Daftar nilai:", nilai)
print(f"Rata-rata nilai adalah: {rata_rata:.2f}")