# for
print("=======for=======")
for index in range(1,5):
    print(f"{index}.Tidak akan mengulang kesalahan kembali")
    print(f"============")

data_karyawan = [
    {
        "nama_lengkap" : "Udin",
        "divisi" : "Programmer",
    },
    {
        "nama_lengkap" : "Fadlan",
        "divisi" : "Tukang lepek",
    },
    {
        "nama_lengkap" : "Tono",
        "divisi" : "Programmer",
    },
    {
        "nama_lengkap" : "Toni",
        "divisi" : "Programmer",
    },
]

def cetak_profile(nama,divisi):
    print(f"Nama : {nama}")
    print(f"divisi : {divisi}")
    print(f"============")

print("=======for list/foreach=======")
for value in data_karyawan:
    cetak_profile(value["nama_lengkap"],value["divisi"])


print("======while======")
# kondisi akan dilihat terlebih dahulu dan memahami syarat diberikan
# count = 5
# harus tau syarat apa yang memberhentikan putaran
count = 0
while count < 5:
    print("ini akan muncul terus menerus")
    count += 1

print("======break and continue======")
count = 1
while count <= 100:
    if count % 2 == 0:
        count += 1
        continue # digunakan untuk melakukan skip 1 putaran
    print(count)
    count +=1
    if count == 30:
        break # memaksa untuk memberhentikan putaran 