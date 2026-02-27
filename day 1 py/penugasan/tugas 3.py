# PROGRAM MENENTUKAN BILANGAN GANJIL DAN GENAP

print("Bilangan 1 - 20")
print("================")

for angka in range(1, 21):
    if angka % 2 == 0:
        print(angka, "adalah bilangan Genap")
    else:
        print(angka, "adalah bilangan Ganjil")