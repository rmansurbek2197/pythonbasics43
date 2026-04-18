class Kitob:
    def __init__(self, nomi, muallifi, janri):
        self.nomi = nomi
        self.muallifi = muallifi
        self.janri = janri
        self.reyting = []

    def reyting_ber(self, reyting):
        self.reyting.append(reyting)

    def ortacha_reyting(self):
        if len(self.reyting) == 0:
            return 0
        return sum(self.reyting) / len(self.reyting)


class Foydalanuvchi:
    def __init__(self, ismi, familiyasi):
        self.ismi = ismi
        self.familiyasi = familiyasi
        self.oxirgi_oxangan_kitoblar = []

    def kitob_oxir(self, kitob):
        self.oxirgi_oxangan_kitoblar.append(kitob)


class Kutubxona:
    def __init__(self):
        self.kitoblar = []
        self.foydalanuvchilar = []

    def kitob_qoshish(self, kitob):
        self.kitoblar.append(kitob)

    def foydalanuvchi_qoshish(self, foydalanuvchi):
        self.foydalanuvchilar.append(foydalanuvchi)

    def taklif(self, foydalanuvchi):
        oxirgi_oxangan_kitoblar = foydalanuvchi.oxirgi_oxangan_kitoblar
        if len(oxirgi_oxangan_kitoblar) == 0:
            return "Hech qanday kitob yo'q"
        oxirgi_oxangan_kitob = oxirgi_oxangan_kitoblar[-1]
        takliflar = []
        for kitob in self.kitoblar:
            if kitob.janri == oxirgi_oxangan_kitob.janri and kitob.nomi != oxirgi_oxangan_kitob.nomi:
                takliflar.append(kitob)
        return takliflar


kutubxona = Kutubxona()
kitob1 = Kitob("Kitob1", "Muallif1", "Janr1")
kitob2 = Kitob("Kitob2", "Muallif2", "Janr1")
kitob3 = Kitob("Kitob3", "Muallif3", "Janr2")
foydalanuvchi = Foydalanuvchi("Ismi", "Familiyasi")
kutubxona.kitob_qoshish(kitob1)
kutubxona.kitob_qoshish(kitob2)
kutubxona.kitob_qoshish(kitob3)
kutubxona.foydalanuvchi_qoshish(foydalanuvchi)
foydalanuvchi.kitob_oxir(kitob1)
print(kutubxona.taklif(foydalanuvchi)) 
kitob1.reyting_ber(5)
kitob2.reyting_ber(4)
print(kitob1.ortacha_reyting())
print(kitob2.ortacha_reyting())