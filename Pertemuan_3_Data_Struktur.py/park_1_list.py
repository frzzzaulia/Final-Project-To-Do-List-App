# jenis-jenis makanan

# C (Create)
# instansiasi
# proses persiapan variabel yang akan dipakai
type_data = []

# CRUD
# add
type_data.append("nasi") # ini di akhir data (append)
type_data.append("ikan")
type_data.append("ayam bakar")
type_data.append("semangka")
type_data.insert(1,"jagung") # ini di awal data (insert) = mau diselipkan di index ke berapa valuenya

# read
print(f"All list data :{type_data}")
# read spesific  value
print(f"index ke 2 : {type_data[2]}")

# update
type_data[4] = "tomat"
print(f"All list data update index ke 4 :{type_data}")

# delete
del type_data[2]
print(f"All list data delete index ke 2 :{type_data}")