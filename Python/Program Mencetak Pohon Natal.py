print("Program Mencetak Pohon Natal")
print("visit us hobingoding.com")
print()
# Input Tinggi Pohon
tinggi = int(input("Input Tinggi Pohon : "))

# Daun Pohon
for i in range(tinggi):
    spasi = " " * (tinggi - 1 - i)
    daun = "*" * (2 * i + 1)
    print(spasi + daun)

# Batang Pohon
print(" " * (tinggi - 1) + "|")
