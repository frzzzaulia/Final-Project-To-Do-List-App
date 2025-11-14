# case
# kelas
data_kelas = {
    "kelas" : 12,
    "jurusan" : ["IPA","IPS"],
    "nama_ketua" : "Udin",
}

# read
print(f"List Dictionary : {data_kelas}")
# read spesific value
print(f"Cara mengambil jurusan IPS : {data_kelas['jurusan'][1]}")


# add value
data_kelas["jumlah_siswa"] = 40
print(f"List Dictionary : {data_kelas}")
# update
data_kelas["jurusan"] = "IPS"
print(f"List Dictionary setelah diupdate : {data_kelas}")
# delete
del data_kelas["jumlah_siswa"]
print(f"List Dictionary setelah didelete : {data_kelas}")
data_kelas["umur rata-rata"] = 17,6
print(f"List Dictionary : {data_kelas}")
