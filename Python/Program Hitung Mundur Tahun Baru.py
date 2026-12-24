import time

print("Program Hitung Mundur Tahun Baru")
print("visit us hobingoding.com")
print()
# Input Tahun dan Lama Hitung Mundur
tahun = int(input("Input Tahun Sekarang : "))
hitungan = int(input("Input Hitung Mundur : "))

# Hitung Mundur
for detik in range(hitungan, 0, -1):
    print(detik)
    time.sleep(1)

# Pergantian Tahun
tahun = tahun + 1
print("Selamat Tahun Baru", tahun)
