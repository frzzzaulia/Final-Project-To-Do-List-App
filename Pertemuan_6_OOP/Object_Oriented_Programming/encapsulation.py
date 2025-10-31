# Case
# mobil

class Mobil :
    warna = "Putih"

    _pelek_ban = "T37" # encapsulation
    _logo_mobil = "Mitsubishi" # object encapsulation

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
    # setter and getter
    # set digunakan untuk merubah nilai
    # get untuk mengambil nilai

    def setPelek(self,nama_pelek):
        self._pelek_ban = nama_pelek

lancer = Mobil("Mitsubishi","Lancer","Hitam")
lancer.getProfile()
print("=============")
lancer.setPelek("Lancer Ring")
lancer.getProfile()