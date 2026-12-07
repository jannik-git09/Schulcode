from schueler import Schueler
from spindverwaltung import Spindverwaltung


def zeige_uebersicht(verwaltung):
    for zeile in verwaltung.get_uebersicht():
        print(zeile)
    print()


verwaltung = Spindverwaltung(3)
lisa = Schueler("Lisa Meyer", "FI-24A")
tom = Schueler("Tom Becker", "FI-24B")
verwaltung.schueler_hinzufuegen(lisa)
verwaltung.schueler_hinzufuegen(tom)

print("Lisa bekommt Spind 2:", verwaltung.spind_vergeben(lisa, 2))
print("Tom bekommt Spind 2:", verwaltung.spind_vergeben(tom, 2))
print("Lisa bekommt Spind 3:", verwaltung.spind_vergeben(lisa, 3))
print("Tom bekommt Spind 7:", verwaltung.spind_vergeben(tom, 7))
print("Tom bekommt Spind 1:", verwaltung.spind_vergeben(tom, 1))
print()
zeige_uebersicht(verwaltung)

print("Lisa gibt zurueck:", verwaltung.spind_zurueckgeben(lisa))
print("Lisa gibt zurueck:", verwaltung.spind_zurueckgeben(lisa))
print()
zeige_uebersicht(verwaltung)
