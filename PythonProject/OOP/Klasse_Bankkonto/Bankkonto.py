class Bankkonto:
    def __init__(self, vorname = "jannik", nachname = "kappmeier", kontonummer = "1670 4976003251", zinssatz = 2.0):
        self.__vorname = vorname
        self.__nachname = nachname
        self.__kontonummer = kontonummer
        self.__zinssatz = zinssatz
        self.__kontostand = 1000.0
        self.__gebuehren = 10.0



    def get_vorname(self):
        return self.__vorname
    def get_nachname(self):
        return self.__nachname

    def get_kontonummer(self):
        return self.__kontonummer

    def get_gebuehren(self):
        return self.__gebuehren


    def get_zinssatz(self):
        return self.__zinssatz


    def kontostand_ermitteln(self):
        return self.__kontostand


    def einzahlen(self, betrag):
        if betrag >= 0:
            self.__kontostand += betrag
            print("Kontostand nach Einzahlung: ", self.kontostand_ermitteln())
        else:
            print("Du kannst keinen negativen Betrag einzahlen!")


    def auszahlen(self, betrag):
        if betrag <= self.__kontostand and betrag > 0:
            self.__kontostand -= betrag
            print("Kontostand nach Abzug:", self.kontostand_ermitteln())
        else:
            print("Nicht genügend Guthaben!")


    def zinsberechnung(self):
        zinssatz = self.get_zinssatz()
        zinsbetrag = self.__kontostand * (zinssatz/100)
        self.__kontostand += zinsbetrag

    def gebuehren_abbuchen(self, gebuehren):
        self.__kontostand -= self.__gebuehren


