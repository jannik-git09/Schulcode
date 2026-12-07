import random

class Feind:

    def __init__(self, name, rolle):
        # Zufällige Auswahl für Name und Rolle vorbereiten
        namen_liste = ["Greg", "Sambambam", "Blocky", "TwenT"]
        rollen_liste = ["Orc", "Goblin", "Geist"]

        # Name und Rolle zufällig setzen
        self.__name = random.choice(namen_liste)
        self.__rolle = random.choice(rollen_liste)

        # Tabellenwerte für die Feinde (analog zu den Infos beim Spieler)
        self.__infosLebenspunkte = {"Orc": 17, "Goblin": 15, "Geist": 13}
        self.__inofsSchadenswert = {"Orc": 14, "Goblin": 16, "Geist": 18}

        # Werte basierend auf der Rolle zuweisen
        self.__maxLebenspunkte = self.__infosLebenspunkte[self.__rolle]
        self.__lebenspunkte = self.__maxLebenspunkte
        self.__maxSchadenswert = self.__inofsSchadenswert[self.__rolle]
        self.__minSchadenswert = self.__maxSchadenswert - 3

    def getStatus(self):
        return (
            f"Feind: {self.__name} | Rolle: {self.__rolle} | "
            f"LP: {self.__lebenspunkte}/{self.__maxLebenspunkte} | "
            f"Schaden: {self.__minSchadenswert}-{self.__maxSchadenswert}"
        )

    def heilen(self):
        pass

    def getLebenspunkte(self):
        return self.__lebenspunkte

    def setLebenspunkte(self, value):
        self.__lebenspunkte = value

    def angreifen(self, Spieler):
        # Nutzt den übergebenen Spieler (hier als Gegener bezeichnet) genau wie beim Spieler
        schadenswert = random.randint(self.__minSchadenswert, self.__maxSchadenswert)
        Spieler.setLebenspunkte(Spieler.getLebenspunkte() - schadenswert)

    def sterben(self):
        print("Der Gegner ist gestorben!")
        exit()