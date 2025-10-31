# Case
# mobil


class Mobil() :
    warna = "Putih"
    _pelek_ban = "T37" 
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

    def setPelek(self,nama_pelek):
        self._pelek_ban = nama_pelek

    def klaksonMobil(self):
        pass 

class Mitsubishi(Mobil): 
    def __init__(self,merek,jenis,warna):
        super().__init__(merek,jenis,warna)

    def kenalpot(self):
        print("Jumlah Kenalpot : 4 Silinder")

    def klaksonMobil(self): 
        print("Tuuuuuuttttttt")

class Honda(Mobil):
    def __init__(self,merek,jenis,warna):
        super().__init__(merek,jenis,warna)

    def kenalpot(self):
        print("Jumlah Kenalpot : 4 Silinder")

    def klaksonMobil(self): 
        print("Teeettttoootttt")

class Toyota(Mobil):
    def __init__(self,merek,jenis,warna):
        super().__init__(merek,jenis,warna)

    def kenalpot(self):
        print("Jumlah Kenalpot : 1 Silinder")

    def klaksonMobil(self): 
        print("Pakai Strobo")

def getKelakson(Mobil):
    Mobil.klaksonMobil()        

lancer = Mitsubishi("Mitsubishi","Lancer","Hitam")
getKelakson(lancer)
civic = Honda("Honda","Civic","Hitam")
getKelakson(civic)
toyota = Toyota("Toyota","Avanza","Hitam")
getKelakson(toyota)