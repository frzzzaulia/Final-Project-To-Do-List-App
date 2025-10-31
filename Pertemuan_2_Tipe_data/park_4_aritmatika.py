x = 3
y = 2

# penjumlahan
hasil = x + y
# hasil ="Rp." + str(hasil) # string concatenate atau menyambungkan string
print(f"Hasil Penjumlahan dari {x} + {y} = {hasil}")
# pengurangan
hasil = x - y
print(f"Hasil Kurang dari {x} - {y} = {hasil}")
# perkalian
hasil = x * y
print(f"Hasil Perkalian dari {x} * {y} = {hasil}")
# pembagian
hasil = x / y
print(f"Hasil Pembagian dari {x} / {y} = {hasil}")
hasil = x // y
print(f"Hasil Pembagian dari {x} // {y} = {hasil}")
# modulus (sisa dari pembagian)
hasil = x % y
print(f"Hasil Modulus dari {x} % {y} = {hasil}")

# incerment
# hasil = hasil + 6
hasil += 6
print(f"Hasil akhir {hasil}")
# decerment
hasil -= 6
print(f"Hasil akhir {hasil}")