print("=================kalkulator sederhana=================")
print()

penjumlahan = 1
pengurangan = 2
perkalian = 3
pembagian = 4

print("----------------pilihan operasi-----------------")
print("1. Penjumlahan")
print("2. Pengurangan")
print("3. Perkalian")
print("4. Pembagian")
print("0. keluar")

while True:
    pilihan = int(input("Masukkan pilihan operasi (1/2/3/4/0): "))

    if pilihan == 0:
        print("Terima kasih telah menggunakan kalkulator.")
        break

    if pilihan in (penjumlahan, pengurangan, perkalian, pembagian):
        angka1 = float(input("masukkan angka pertama: "))           
        angka2 = float(input("masukkan angka kedua: "))

        if pilihan == penjumlahan:
            hasil = angka1 + angka2
            print(f"Hasil penjumlahan: {hasil}")
        elif pilihan == pengurangan:
            hasil = angka1 - angka2
            print(f"Hasil pengurangan: {hasil}")
        elif pilihan == perkalian:
            hasil = angka1 * angka2
            print(f"Hasil perkalian: {hasil}")
        elif pilihan == pembagian:
            if angka2 != 0:
                hasil = angka1 / angka2
                print(f"Hasil pembagian: {hasil}")
        else:
             print("Error: Pembagian oleh nol tidak diizinkan.")
    else:
        print("pilihan tidak valid. Silakan pilih operasi yang tersedia.")
