# Case
# mobil
from abc import ABC,abstractclassmethod

class Mobil(ABC) :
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

    @abstractclassmethod
    def klaksonMobil(self):
        pass #abstract

class Mitsubishi(Mobil): #inheritance
    def __init__(self,merek,jenis,warna):
        super().__init__(merek,jenis,warna)

    def kenalpot(self):
        print("Jumlah Kenalpot : 4 Silinder")

    def klaksonMobil(self): #overrider method menulis ulang method
        print("Tuuuuuuttttttt")

lancer = Mitsubishi("Mitsubishi","Lancer","Hitam")
lancer.getProfile()
lancer.kenalpot()
lancer.klaksonMobil()