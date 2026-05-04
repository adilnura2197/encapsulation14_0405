class Kafe:
    def __init__(self, nomi, daromad):
        self.nomi = nomi
        self.__daromad = daromad

    def sotuv(self, summa):
        self.__daromad += summa

    def harajat(self, summa):
        self.__daromad -= summa

    def info(self):
        print(f"Nomi: {self.nomi}")
        print(f"Daromad: {self.__daromad}")


k1 = Kafe("Sofra", 200)
k1.sotuv(200)
k1.info()

k1.harajat(100)
k1.info()
