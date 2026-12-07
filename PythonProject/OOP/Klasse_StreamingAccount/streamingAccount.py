class StreamingAccount:
    def __init__(self, kundenname, kundennummer, abonnement, monatlicher_preis, status):
        self.__kundenname = kundenname
        self.__kindennummer = kundennummer
        self.__abonnement = abonnement
        self.__monatlicher_preis = monatlicher_preis
        self.__status = status

    def aktivieren(self):
        if self.__status:
            print("Bereits Aktiv!")
        else:
            self.__status = True


    def deaktivieren(self):
        if self.__status:
            self.__status = False
        else:
            print("Bereits Deaktiviert!")

    def abonnenment_aendern(self, neues_abonnement):
        self.__abonnement = neues_abonnement

    def monatlicher_preis_aendern(self, neues_monatlicher_preis):
        self.__monatlicher_preis = neues_monatlicher_preis

    def preis_berrechnen(self, monate):
        kosten = self.__monatlicher_pries * monate
        return kosten

    def uberpruefung_aktiv(self):
        if self.__status == True:
            return "Abonnement ist aktiv!"
        else:
            return "Abonnement ist nicht aktiv!"

    def berrechnung_rabbataktion(self, rabattaktion):
        monate = int(input("Für wie viele Monate soll berrechnet werden: "))
        kosten_oRabatt = self.preis_berrechnen(monate)
        kosten_mRabatt = kosten_oRabatt * (rabattaktion*100)
        return kosten_mRabatt



