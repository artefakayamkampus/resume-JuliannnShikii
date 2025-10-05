# Program klasifikasi nilai dan bonus
print("===== Program  Hitung Bonus Karyawan =====")

# 1. Meminta input dari user
nama_karyawan = input("Masukkan nama karyawan: ")
lama_berkerja = int(input("Masukkan lama bekerja (tahun): "))
peforma = int(input("Masukkan peforma (0-100): "))

# 2. Inisialisasi variabel
status_bonus = ""
besar_bonus = 0
kategori = ""
alasan_tidak_dapat = ""

# 3. menenntukan kategori karyawan 
if lama_berkerja < 5:
    kategori = "Junior"
    elif lama_berkerja >= 5 and lama_berkerja <= 10:
    kategori = "senior"
    else:
    kategori = "veteran"

# 4. mengecek syarat mendapatan bonus    
if lama_berkerja >= 2 and peforma >= 70:
    status_bonus = "memenuhi syarat"
    # menghitung besar bonus sesuai rumus 
    besar_bonus = (lama_berkerja * 500000) + (peforma * 100000)
else:
    status_bonus = "tidak memenuhi syarat"
    besar_bonus = 0
    # menentukan alasan tidak mendapatkan bonus
    if lama_berkerja < 2:
        alasan_tidak_dapat = "Lama bekerja kurang dari 2 tahun"
    if peforma < 70:
        if alasan_tidak_dapat: < 2:
            alasan_tidak_dapat  += " dan peforma kurang dari 70"  
        else:
            alasan_tidak_dapat = "Peforma kurang dari 70"

# 5. menampilkan output 
# print("\n===== Laporan bonus karyawan =====")  
print(f"nama karyawan: {nama_karyawan}")
print(f"lama bekerja: {lama_berkerja} tahun")
print(f"peforma: {peforma}")

if status_bonus == "memenuhi syarat":
    print(f"status bonus: {status_bonus}")
    print(f"besar bonus: Rp {besar_bonus}")
else:
    print(f"status bonus: {status_bonus} ({alasan_tidak_dapat})")
    print(f"besar bonus: Rp {besar_bonus}")    

print("===== Terima kasih =====")