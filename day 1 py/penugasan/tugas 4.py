# Program Membuat Pola Segitiga Bintang

baris = 10

print("Masukkan jumlah baris:", baris)

for i in range(1, baris + 1):
    # Cetak spasi
    for j in range(baris - i):
        print(" ", end="")
    
    # Cetak bintang
    for k in range(i):
        print("* ", end="")
    
    print()