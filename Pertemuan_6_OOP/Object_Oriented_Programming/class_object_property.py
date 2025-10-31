# Case
# mobil

class Mobil : # mobil disebut name class dan ini contoh class
    # property public
    # object yang mudah diganti dan boleh diganti sama siapapun
    warna = "Putih" # warna disebut object
    # property private
    # object yang tidak mudah diganti tapi diperbolehkan
    _pelek_ban = "T37"
    # property protected
    # object yang tidak bisa diubah di luar kelas tersebut
    _logo_mobil = "Mitsubishi"

    def __init__(self, merek, jenis, warna):
        self. merek = merek
        self.warna = warna
        self. jenis = jenis

    def getProfile(self):
        print(f"merek : {self.merek}")
        print(f"warna : {self.warna}")
        print(f"jenis : {self.jenis}")
        print(f"pelek : {self._pelek_ban}")
        print(f"logo mobil: {self._logo_mobil}")



honda = Mobil("Honda","Civic","Hitam")
honda.getProfile()