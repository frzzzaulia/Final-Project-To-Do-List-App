kota = "Bogor"
tanggal = "10/Oct/2025"
jumlah_lampiran = 1
nama_atasan = "Budiansyah"
jabatan = "Marketing Manager"
nama_perusahaan = "PT.Semua Bahagia"
alamat = "Jalan TB.Simatupang no 31, Jakarta Selatan"

# positional argument
# \n = new line (enter)
print("{0},{1}\nPerihal:Surat Izin Sakit\nLampiran:{2}\n\nKepada Yth,\n{3}\n{4}\n{5}\n{6}".format(kota,tanggal,jumlah_lampiran,nama_atasan,jabatan,nama_perusahaan,alamat)) 


# keyword argument
print("{kota},{tanggal}\nPerihal:Surat Izin Sakit\nLampiran:{jumlah_lampiran}\n\nKepada Yth,\n{nama_atasan}\n{jabatan}\n{nama_perusahaan}\n{alamat}".format(kota=kota,tanggal=tanggal,jumlah_lampiran=jumlah_lampiran,nama_atasan=nama_atasan,jabatan=jabatan,nama_perusahaan=nama_perusahaan,alamat=alamat)) 


# shortcut formatting
print(f"{kota},{tanggal}\nPerihal:Surat Izin Sakit\nLampiran:{jumlah_lampiran}\n\nKepada Yth,\n{nama_atasan}\n{jabatan}\n{nama_perusahaan}\n{alamat}")