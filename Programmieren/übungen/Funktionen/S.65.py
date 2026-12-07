def main():
    menue_anzeigen()
def menue_anzeigen():
    print("==========")
    print(" Menü")
    print("==========")
    print(" 1. Aufgabe: 1")
    print(" 2. Aufgabe: 2")
    eingabe = int(input("Geben sie eine Zahl ein: "))
    print("\n")
    if eingabe == 1:
        aufgabe1()
    elif eingabe == 2:
        aufgabe2()
    else:
        print("Zahl nicht im Berreich!")
        menue_anzeigen()
def aufgabe1():
    bestellwert = float(input("Was ist der Bestellwert der Ware: "))
    if bestellwert < 100.00:
        rechnungsbetrag = bestellwert + 5.5
        print(f"Der Rechnungsbetrag ist {rechnungsbetrag}")
    elif bestellwert >= 100.00:
        rechnungsbetrag = bestellwert
        print(f"Der Rechnungsbetrag ist {rechnungsbetrag}")
    else:
        print("Ungültige Eingabe")
        aufgabe1()
def aufgabe2():
    zahl1 = float(input("Geben sie mir die erste Zahl: "))
    zahl2 = float(input("Geben sie mir der zweite Zahl: "))
    if zahl1 > zahl2:
        print(f"Die kleinste Zahl ist {zahl2}")
    else:
        print(f"Die kleinste Zahl ist {zahl1}")
main()