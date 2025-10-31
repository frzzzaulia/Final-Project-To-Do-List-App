# case
data_karyawan = [
    {
        "nama_lengkap" : "Udin",
        "divisi" : "Programmer",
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

# format dasar function
# def namaFunction(parameter):
#   Kegiatan apa yang mau kamu lakukan
# function void
# function yang tidak mengeluarkan apa pun hasilnya
def cetak_profile(nama,divisi):
    print(f"Nama : {nama}")
    print(f"divisi : {divisi}")
    print(f"============")

print(f"======List Divisi======")
cetak_profile(data_karyawan[0]["nama_lengkap"],data_karyawan[0]["divisi"])
cetak_profile(data_karyawan[1]["nama_lengkap"],data_karyawan[1]["divisi"])
cetak_profile(data_karyawan[2]["nama_lengkap"],data_karyawan[2]["divisi"])

# function non void
def luas_persegi_panjang(panjang,lebar):
    hasil = panjang * lebar
    return hasil # ini yang disebut mengeluarkan nilai


hasil_penjumlahan_luas_persegi = luas_persegi_panjang(3,20)
print(f"Luas dari persegi dengan lebar 3 dan panjang 20 adalah {hasil_penjumlahan_luas_persegi}")