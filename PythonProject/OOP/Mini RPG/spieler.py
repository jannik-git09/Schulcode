import random


class Spieler:

    def __init__(self, name, rolle):
        self.__name = name
        self.__rolle = rolle
        self.__infosLebenspunkte = {"kämpfer": 19, "kogenschütze": 17, "magier": 15}
        self.__inofsSchadenswert = {"kämpfer": 14, "bogenschütze": 17, "magier": 20}
        self.__maxLebenspunkte = self.__infosLebenspunkte[rolle]
        self.__lebenspunkte = self.__maxLebenspunkte
        self.__maxSchadenswert = self.__inofsSchadenswert[rolle]
        self.__minSchadenswert = (self.__maxSchadenswert - 3)
        self.__lebenstraenke = 3


    def getStatus(self):
        return (
            f"Spieler: {self.__name} | Rolle: {self.__rolle} | "
            f"LP: {self.__lebenspunkte}/{self.__maxLebenspunkte} | "
            f"Schaden: {self.__minSchadenswert}-{self.__maxSchadenswert} | "
            f"Tränke: {self.__lebenstraenke}"
        )

    def heilen(self):
        if self.__lebenstraenke > 0:
            if self.__lebenspunkte < self.__maxLebenspunkte:
                self.__lebenspunkte = self.__maxLebenspunkte
                self.__lebenstraenke -= 1
                print(
                    f"{self.__name} hat einen Heiltrank getrunken. LP auf {self.__maxLebenspunkte} maximiert!"
                )
            else:
                print("Deine Lebenspunkte sind bereits voll!")
        else:
            print("Keine Lebenstränke mehr übrig!")

    def getLebenspunkte(self):
        return self.__lebenspunkte

    def setLebenspunkte(self, value):
        self.__lebenspunkte = value

    def angreifen(self, Gegener):
        schadenswert = random.randint(self.__minSchadenswert, self.__maxSchadenswert)
        neue_lp = Gegener.getLebenspunkte() - schadenswert
        Gegener.setLebenspunkte(neue_lp)
        print(f"Du hast dem Gegner {schadenswert} Schaden zugefügt!")

    def sterben(self):
        print("Der Spieler ist gestorben!")
        exit()