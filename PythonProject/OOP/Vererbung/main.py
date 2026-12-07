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
    def __init__(self, zone, verfallsdatum):
        self._zone = zone
        self._verfallsdatum = verfallsdatum

    @abstractmethod
    def ist_gueltig(self, datum, zone, name):
        pass


class Einzelticket(Ticket):
    def __init__(self, zone, verfallsdatum):
        super().__init__(zone, verfallsdatum)

    def ist_gueltig(self, datum, zone, name):
        return self._zone == zone and datum <= self._verfallsdatum


class Mehrfachticket(Ticket):
    def __init__(self, zone, anzahl_Fahrten):
        super().__init__(zone, None)
        self._anzahl_Fahrten = anzahl_Fahrten

    def ist_gueltig(self, datum, zone, name):
        gueltig = self._zone == zone and self._anzahl_Fahrten > 0
        if gueltig:
            self._anzahl_Fahrten -= 1
        return gueltig


class Generalticket(Ticket):
    def __init__(self, name, verfallsdatum):
        super().__init__(None, verfallsdatum)
        self._name = name

    def ist_gueltig(self, datum, zone, name):
        return self._name == name and datum <= self._verfallsdatum


def zaehle_schwarzfahrer(fahrgaeste, zone, datum):
    schwarzfahrer = 0
    for f in fahrgaeste:
        ticket = f.get_ticket()

        if ticket is None or not ticket.ist_gueltig(datum, zone, f.get_name()):
            schwarzfahrer += 1
    return schwarzfahrer

zone = "A"
datum = datetime.date(2026, 10, 12)

fahrgaeste = [
    Fahrgast("Anna", Einzelticket("A", datetime.date(2026, 10, 12))),
    Fahrgast("Ben", Einzelticket("B", datetime.date(2026, 10, 20))),
    Fahrgast("Cem", Mehrfachticket("A", 3)),
    Fahrgast("Dana", Mehrfachticket("A", 0)),
    Fahrgast("Emil", Generalticket("Emil", datetime.date(2026, 12, 31))),
    Fahrgast("Fiona", Generalticket("Emil", datetime.date(2026, 12, 31))),
    Fahrgast("Gregor", Generalticket("Gregor", datetime.date(2026, 9, 30))),
    Fahrgast("Hanna", None)
]

anzahl = zaehle_schwarzfahrer(fahrgaeste, zone, datum)
print("Anzahl der Schwarzfahrer:", anzahl)