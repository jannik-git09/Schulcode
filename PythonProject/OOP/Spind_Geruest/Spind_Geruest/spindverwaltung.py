from spind import Spind
from schueler import Schueler


class Spindverwaltung:
    def __init__(self, anzahl: int):
        # Komposition: die Verwaltung erzeugt ihre Spinde selbst
        self.__spinde = []
        for nr in range(1, anzahl + 1):
            self.__spinde.append(Spind(nr))
        # Aggregation: Schueler werden von aussen hinzugefuegt
        self.__schueler_liste = []



    '''• Hängt den übergebenen Schüler an __schueler_liste an.
       • Der Schüler wird vorher in main.py erzeugt und existiert auch ohne die Verwaltung 
        – das ist die Aggregation.'''

    def schueler_hinzufuegen(self, schueler: Schueler) -> None:
        self.__schueler_liste.append(schueler)

        '''• Geht die Liste __spinde der Reihe nach durch.
• Stimmt get_nummer() eines Spinds mit nummer überein, wird genau dieser Spind zurückgegeben.
• Gibt es keinen Spind mit dieser Nummer, wird None zurückgegeben.
• Diese Methode wird von spind_vergeben() benutzt.'''

    def spind_suchen(self, nummer: int):
        for spind in self.__spinde:
            if spind.get_nummer() == nummer:
                return spind
            return None

    '''Sucht den Spind mit spind_suchen(nummer).
        2. Gibt False zurück, wenn einer dieser Fälle zutrifft:
             ◦ Es gibt keinen Spind mit dieser Nummer (Ergebnis ist None).
             ◦ Der Spind ist schon belegt (ist_frei() liefert False).
              ◦ Der Schüler hat schon einen Spind (get_spind() ist nicht None).
        3. Sonst wird die Beziehung auf beiden Seiten gesetzt: spind.set_mieter(schueler) und schueler.set_spind(spind).
        4. Gibt True zurück.'''

    def spind_vergeben(self, schueler: Schueler, nummer: int) -> bool:
        spind = self.spind_suchen(nummer)
        if spind is None or spind.ist_frei == False or schueler.get_spind() is not None:
            return False
        spind.set_mieter(schueler)
        schueler.set_spind(spind)
        return True

    ''' 1. Holt den Spind des Schülers mit schueler.get_spind().
        2. Ist das Ergebnis None, hat der Schüler keinen Spind → False zurückgeben.
        3. Sonst wird die Beziehung auf beiden Seiten gelöst: spind.set_mieter(None) und schueler.set_spind(None).
        4. Gibt True zurück. Der Spind ist danach wieder frei'''

    def spind_zurueckgeben(self, schueler: Schueler) -> bool:
        spind = schueler.get_spind()

        if spind is None:
            return False

        spind.set_mieter(None)
        schueler.set_spind(None)
        return True


    '''• Legt eine leere Liste an.
        • Fügt für jeden Spind in __spinde den Text von get_info() hinzu, in der Reihenfolge der Spindnummern.
        • Gibt die Liste zurück. Die Ausgabe mit print() macht erst main.py.
        • Beispiel für einen Eintrag: "Spind 2: Lisa Meyer (BF252)" oder "Spind 3: frei".'''

    def get_uebersicht(self) -> list:
        leere_liste = []
        for spind in self.__spinde:
            leere_liste.append(spind.get_info())
        return leere_liste
