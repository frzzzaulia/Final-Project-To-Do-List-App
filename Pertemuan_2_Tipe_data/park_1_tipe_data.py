# komentar/pagar (#)
# tipe data yang tidak akan pernah dieksekusi sama program
# digunakan menandai atau mematikan coding untuk sementara

# tipe data numeric
# integer
a = 10
print("Contoh tipe data integer (int) : {0}".format(a))
b = 3.14
print("Contoh tipe data float (float) : {0}".format(b))
c = 2 + 3j
print("Contoh tipe data complex (complex) : {0}".format(c))

# tipe sequence
# list
d = [1,2,3,4,5,6,7,8]
print("Contoh tipe data list (list) : {0}".format(d))
# truplet
e = (4,5,6)
print("Contoh tipe data truplet (truplet) : {0}".format(e))
# range
f = range(1,5)
print("Contoh tipe data range (range) : {0}".format(f))

# type string
nama_lengkap ="Muhammad Farhan Aulia Rauf"
print("Contoh tipe data string (str) : {0}".format(nama_lengkap))

# type maping
profile = {
    "nama" : "Muhammad Farhan Aulia Rauf",
    "umur" : 20,
    }
print("Contoh tipe data maping (dict) : {0}".format(profile))

# type set
g = {1,2,3}
print("Contoh tipe data set (set) : {0}".format(g))
h = frozenset({4,5,6,7})
print("Contoh tipe data frozenset (forzenset) : {0}".format(h))

# type boolean
# cuman bisa di sisi salah satu True (1) or False (0)
kondisi_badan = True
print("Contoh tipe data boolean (bol) : {0}".format(kondisi_badan))

# tipe Binary
i = 0b01000001
# desimal = int(i)
# char = chr(desimal)
char = chr(int(i))
print(char)
j = bytearray(d)
print(j)
k = memoryview(j)
print(k)