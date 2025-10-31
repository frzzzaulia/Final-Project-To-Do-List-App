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

    def setPelek(self,nama_pelek):
        self._pelek_ban = nama_pelek

class Mitsubishi(Mobil): #inheritance
    def __init__(self,merek,jenis,warna):
        super().__init__(merek,jenis,warna)
    # self itu artinya ia menggunakan object yang ada pada semua class
    def kenalpot(self):
        print("Jumlah Kenalpot : 4 Silinder")


lancer = Mitsubishi("Mitsubishi","Lancer","Hitam")
lancer.getProfile()
lancer.kenalpot()