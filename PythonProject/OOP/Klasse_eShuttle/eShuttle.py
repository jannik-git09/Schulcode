class EShuttle:

    def __init__(self, id, standort, verbrauch, akkukapazitaet, sitzplaetze, personenkapazitaet):
        self.__id = id
        self.__standort = standort
        self.__verbrauch = verbrauch
        self.__akkukapazitaet = akkukapazitaet
        self.__sitzplaetze = sitzplaetze
        self.__personenkapazitaet = personenkapazitaet
        self.__kmStand = 0.0
        self.__akkustand = akkukapazitaet


        self.__reservierungen = {}
        for sitzplatz in range(1, sitzplaetze+1):
            self.__reservierungen[sitzplatz] = None

        self.__belegung = {}
        for sitzplatz in range(1, sitzplaetze+1):
            self.__belegung[sitzplatz] = None

        self.__stehende_personen = []


    def set_standort(self, value):
        self.__standort = value

    def get_standort(self):
        return self.__standort

    def reservieren(self, ticketnummer, sitzplatz):
        if sitzplatz not in self.__reservierungen:
            print("Die Reservierung war nicht erfolgreich! Grund: Sitzplatz ist nicht vorhanden!")
        elif self.__reservierungen[sitzplatz] is not None:
            print("Die Reservierung war nicht erfolgreich! Grund: Sitzplatz ist reserviert!")
        else:
            self.__reservierungen[sitzplatz] = ticketnummer
            print("Die Reservierung war erfolgreich!")

    def einsteigen(self, ticketnummer):
        anzahl_sitzend = 0
        for sitzplatz in self.__belegung:
            if self.__belegung[sitzplatz] is not None:
                anzahl_sitzend += 1
        anzahl_personen = len(self.__stehende_personen) + anzahl_sitzend

        if anzahl_personen >= self.__personenkapazitaet:
            print(f"Einsteigen für Ticketnummer {ticketnummer} ist nicht möglich!")
            return

        reservierter_platz = None
        for sitzplatz in self.__reservierungen:
            if self.__reservierungen[sitzplatz] == ticketnummer:
                reservierter_platz = sitzplatz

        if reservierter_platz is not None:
            self.__belegung[reservierter_platz] = ticketnummer
            print(f"Ticketnummer {ticketnummer} kann auf seinem reserviertem Platz {reservierter_platz} einsteigen")
            return

        for sitzplatz in self.__belegung:
            if self.__belegung[sitzplatz] is None:
                self.__belegung[sitzplatz] = ticketnummer
                print(f"Ticketnummer {ticketnummer} kann auf dem freien Platz {sitzplatz} einsteigen")
                return

        self.__stehende_personen.append(ticketnummer)
        print(f"Ticketnummer {ticketnummer} kann als Stehplatz einsteigen.")

    def aussteigen(self, ticketnummer):
        for sitzplatz in self.__belegung:
            if self.__belegung[sitzplatz] == ticketnummer:
                self.__belegung[sitzplatz] = None
                print(f"Ticketnummer {ticketnummer} ist ausgestiegen und Sitzplatz {sitzplatz} ist nun wieder frei.")
                return
        if ticketnummer in self.__stehende_personen:
            self.__stehende_personen.remove(ticketnummer)
            print(f"Ticketnummer {ticketnummer} ist von seinem (Stehplatz) ausgestiegen.")
            return

        print(f"Aussteigen nicht möglich! Ticketnummer {ticketnummer} ist nicht im Shuttle!")



    def fahren(self, strecke):
        verbrauch_fuer_strecke = self.__verbrauch / 100 * strecke
        if self.__akkustand >= verbrauch_fuer_strecke:
            self.__kmStand += strecke
            self.__akkustand -= verbrauch_fuer_strecke
            print("Die Strecke wurde erfolgreich zurückgelegt!")
        else:
            print("Die Strecke konnte nicht zurückgelegt werden!")

    def aufladen(self):
            geladene_menge = self.__akkukapazitaet - self.__akkustand
            self.__akkustand = self.__akkukapazitaet
            print(f"Der eShuttle wurde mit {geladene_menge} Mengen geladen.")

    def datenausgabe(self):
        print("===== DATEN DES SHUTTLES =====")
        print(f"ID:                  {self.__id}")
        print(f"Standort:            {self.__standort}")
        print(f"Verbrauch:           {self.__verbrauch} pro 100 km")
        print(f"Akkukapazität:       {self.__akkukapazitaet}")
        print(f"Aktueller Akkustand: {self.__akkustand}")
        print(f"Kilometerstand:      {self.__kmStand}")
        print(f"Sitzplätze gesamt:   {self.__sitzplaetze}")
        print(f"Personenkapazität:   {self.__personenkapazitaet}")

        print("\n----- Sitzplätze -----")
        for sitzplatz in self.__belegung:
            reservierung = self.__reservierungen[sitzplatz]
            belegung = self.__belegung[sitzplatz]
            print(f"  Platz {sitzplatz}: Reservierung = {reservierung}, Belegung = {belegung}")

        anzahl_sitzend = 0
        for sitzplatz in self.__belegung:
            if self.__belegung[sitzplatz] is not None:
                anzahl_sitzend += 1
        anzahl_personen = len(self.__stehende_personen) + anzahl_sitzend

        print("\n----- Auslastung -----")
        print(f"Aktuelle Anzahl an Personen: {anzahl_personen}")
        print(f"Davon Stehplätze:            {len(self.__stehende_personen)}")
        print("===============================")