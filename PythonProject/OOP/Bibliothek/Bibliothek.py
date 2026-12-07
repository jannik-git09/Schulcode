
class Bibliothek:
    def __init__(self):
        self.__buecher = []
        self.__schueler = []

    def get_buecher(self):
        return self.__buecher

    def get_schueler(self):
        return self.__schueler

    def buchAufnehmen(self, neues_buch):
        for b in self.__buecher:
            if b.get_ISBN() == neues_buch.get_ISBN():
                return False
        self.__buecher.append(neues_buch)
        return True

    def schuelerAufnehmen(self, neuer_schueler):
        for s in self.__schueler:
            if s.get_schuelerID() == neuer_schueler.get_schuelerID():
                return False
        self.__schueler.append(neuer_schueler)
        return True

    def buch_ausleihen(self, schuelerId, isbn):
        gefunden_schueler = None
        for s in self.__schueler:
            if s.get_schuelerID() == schuelerId:
                gefunden_schueler = s
                break

        if gefunden_schueler is None:
            print("Schüler wurde nicht gefunden.")
            return False

        gefunden_buch = None
        for b in self.__buecher:
            if b.get_ISBN() == isbn:
                gefunden_buch = b
                break

        if gefunden_buch is None:
            print("Buch wurde nicht gefunden.")
            return False

        if gefunden_schueler.buchHinzufuegen(gefunden_buch):
            gefunden_buch.ausleiherHinzufuegen(gefunden_schueler)
            return True

        return False

    def buch_zurueckgeben(self, isbn):
        gefunden_buch = None
        for b in self.__buecher:
            if b.get_ISBN() == isbn:
                gefunden_buch = b
                break

        if gefunden_buch is None or not gefunden_buch.istAusgeliehen():
            print("Buch wurde nicht ausgeliehen.")
            return False

        schueler = gefunden_buch.get_ausgeliehenVon()

        if schueler is not None:
            schueler.buchRueckgabe(gefunden_buch)

        gefunden_buch.ausleiherEntfernen()
        return True

    def ausgelieheneBuecher(self, schuelerId):
        for s in self.__schueler:
            if s.get_schuelerID() == schuelerId:
                return s.getausgelieheneBuecher()
        return None

    def buecherAnzeigen(self, buecher):
        if not buecher:
            return "Keine Bücher vorhanden."

        ausgabe = []
        for buch in buecher:
            ausgabe.append(f"Titel: {buch.get_titel()}, Autor: {buch.get_autor()}, ISBN: {buch.get_ISBN()}, Status: {buch.istAusgeliehen()}")

        for buch in ausgabe:
            print(buch)


