from OOP.Klasse_Bankkonto.Bankkonto import Bankkonto

mein_konto = Bankkonto()

def menu():
    print("== MENU ==")
    print("1. Einzahlen")
    print("2. Auzahlen")
    print("3. Kontostand Anzeigen")
    print("4. Beenden")
    print("==========")

def daten_anzeigen():
    print("----- Kontodaten -----")
    print("Kontonummer: ", mein_konto.get_kontonummer())
    print(f"Besitzer: {mein_konto.get_vorname()} {mein_konto.get_nachname()}")
    print("Kontostand: ", mein_konto.kontostand_ermitteln())
    print("--------------------")

name = mein_konto.get_vorname()
print(f"Herzlich Wilkommen in {name}´s Bankkonto")
print("Für jeden Vorgang wird eine Gebühr von 10€ erhoben, die automatisch abgezogen werden.")
vorgang = 0

while True:
    menu()
    auswahl = int(input("Auswahl: "))
    print()
    if auswahl == 1:
        betrag = int(input("Einzahlender Betrag: "))
        if betrag >= 0:
            vorgang += 1
        mein_konto.einzahlen(betrag)
        print()
        input()

    elif auswahl == 2:
        if betrag < mein_konto.kontostand_ermitteln():
            vorgang += 1
        betrag = int(input("Betrag zum auszahlen: "))
        mein_konto.auszahlen(float(betrag))
        print()
        input()

    elif auswahl == 3:
        vorgang += 1
        daten_anzeigen()
        print()
        input()

    elif auswahl == 4:
        print("Der Vorang wird beendet!")
        break

    print("Da du einen Vorgang erledigt hast werden die Gebühren nun abgebucht!")
    mein_konto.gebuehren_abbuchen(mein_konto.get_gebuehren())
    kontostand = mein_konto.kontostand_ermitteln()
    print("Neuer Kontostand: ", kontostand)
    print()

    if vorgang % 3 == 0:
        mein_konto.zinsberechnung()
        print("Da du bei uns 3 Vorgänge erledigt hast bekommst du 2% Zinsen")
        kontostand = mein_konto.kontostand_ermitteln()
        print("Neuer Kontostand: ", kontostand)
        print()










