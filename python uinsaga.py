def kalkulator():
    print("=== kalkulator sederhana ===")
    print("pilih sistem operasi")
    print("1. Tambah (+)")
    print("2. Kurang (-)")
    print("3. Kali (*)")
    print("4. Bagi (/)")

    operasi = input("masukkan pilihan (1/2/3/4): ")

    if operasi in ['1', '2', '3', '4']:
        num1 = float(input("masukkan angka pertama: "))
        num2 = float(input("masukkan angka kedua: "))

        if operasi == '1':
            hasil = num1 + num2
            print(f"{num1} + {num2} = {hasil}")

        elif operasi == '2':
            hasil = num1 - num2
            print(f"{num1} - {num2} = {hasil}")

        elif operasi == '3':
            hasil = num1 * num2
            print(f"{num1} * {num2} = {hasil}")

        elif operasi == '4':
            if num2 != 0:
                hasil = num1 / num2
                print(f"{num1} / {num2} = {hasil}")
            else:
                print("Error: Pembagian dengan nol tidak diperbolehkan.")

    else:
        print("Input tidak valid. Silakan pilih antara 1, 2, 3, atau 4.")
kalkulator()
#akhir program