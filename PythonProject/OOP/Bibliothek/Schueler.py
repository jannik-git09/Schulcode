class Schueler:
    def __init__(self, name: str, klassenstufe: int, schuelerID: int):
        self.__name = name
        self.__klassenstufe = klassenstufe
        self.__schuelerID = schuelerID
        self.__ausgeliehene_buecher = []
        self.__MAX_BUECHER = 5

    def get_name(self):
        return self.__name

    def get_schuelerID(self):
        return self.__schuelerID

    def get_MAX_BUCHER(self):
        return self.__MAX_BUECHER

    def buchHinzufuegen(self, buch):
        if self.__MAX_BUECHER > 0:
            self.__ausgeliehene_buecher.append(buch)
            self.__MAX_BUECHER -= 1
            return True
        elif self.__MAX_BUECHER == 0:
            print("Der Schüler hast bereits 5 Bücher ausgeliehen!")
            return False


    def buchRueckgabe(self, buch):
        if buch in self.__ausgeliehene_buecher:
            self.__ausgeliehene_buecher.remove(buch)
            self.__MAX_BUECHER += 1
            return True
        else:
            print("Das Buch ist nicht vorhanden")
            return False

    def getausgelieheneBuecher(self):
        return self.__ausgeliehene_buecher