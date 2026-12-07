from abc import ABC, abstractmethod
import datetime


class Fahrgast:
    def __init__(self, name, ticket):
        self.__name = name
        self.__ticket = ticket

    def get_name(self):
        return self.__name

    def get_ticket(self):
        return self.__ticket

    def set_name(self, name):
        self.__name = name

    def set_ticket(self, ticket):
        self.__ticket = ticket


class Ticket(ABC):
    def __init__(self, preis):
        self._preis = preis

    @abstractmethod
    def ist_gueltig(self, datum, zone, name):
        pass


class Einzelticket(Ticket):
    def __init__(self, preis, zone, verfallsdatum):
        super().__init__(preis)
        self._zone = zone
        self._verfallsdatum = verfallsdatum

    def ist_gueltig(self, datum, zone, name):
        return self._zone == zone and datum <= self._verfallsdatum


class Mehrfachticket(Ticket):
    def __init__(self, preis, zone, anzahl_Fahrten):
        super().__init__(preis)
        self._anzahl_Fahrten = anzahl_Fahrten
        self._zone = zone

    def ist_gueltig(self, zone, datum, name):
        gueltig = self._zone == zone and self._anzahl_Fahrten > 0
        if gueltig:
            self._anzahl_Fahrten -= 1
        return gueltig, self._anzahl_Fahrten


class Generalticket(Ticket):
    def __init__(self, preis, name, verfallsdatum):
        super().__init__(preis)
        self._name = name
        self._verfallsdatum = verfallsdatum

    def ist_gueltig(self, zone, datum, name):
        return self._name == name and datum <= self._verfallsdatum


def zaehle_schwarzfahrer(fahrgaeste, zone, datum):
    schwarzfahrer = 0
    for f in fahrgaeste:
        if not f.ist_gueltig(datum, zone, f.get_name()):
            schwarzfahrer += 1
    return schwarzfahrer

datum = datetime.date(2026, 10, 12)

fahgaeste  = [(Fahrgast("Anna", Einzelticket("A", datetime.date(2026, 10, 12)))),
              (Fahrgast("Ben", Einzelticket("A", datetime.date(2026, 10, 20)))),
              (Fahrgast("Cem", Mehrfachticket("A", 3))]