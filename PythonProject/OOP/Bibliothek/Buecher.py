class Buch:
    def __init__(self, titel: str, autor: str, ISBN: str):
        self.__titel = titel
        self.__autor = autor
        self.__ISBN = ISBN
        self.__ausgeliehenVon = None

    def get_ISBN(self):
        return self.__ISBN

    def get_titel(self):
        return self.__titel

    def get_autor(self):
        return self.__autor

    def get_ausgeliehenVon(self):
        return self.__ausgeliehenVon

    def istAusgeliehen(self):
        if self.__ausgeliehenVon == None:
            return False
        else:
            return True

    def ausleiherEntfernen(self):
        self.__ausgeliehenVon = None

    def ausleiherHinzufuegen(self, schueler):
        self.__ausgeliehenVon = schueler