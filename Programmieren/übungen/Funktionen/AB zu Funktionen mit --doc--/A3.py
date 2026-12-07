import random

maximum = int(input("Bitte geben Sie das Maximum für die Zufallszahlen ein: "))
anzahl = int(input("Bitte geben Sie ein, wie viele zufällige Zahlen addiert werden sollen: "))
print("---------------")
def addiereZahlen(maximum, anzahl):
    """
    Funktion soll zufälligeZahlen aus zahlenberreich(0 bis max Zahl)

    :param maximum: maximale Zahl
    :type: int

    :param anzahl: anzahl an zu addierende Zahlen
    :type: int

    :return: Ergebniss Addition
    :rtype: int
    """
    erg = 0
    while anzahl != 0:
        erg += random.randint(0, maximum)
        anzahl -= 1
    return erg

erg1 = addiereZahlen(maximum, anzahl)
erg2 = addiereZahlen(maximum, anzahl)

print(f"Ergebnis der 1. Addition: {erg1}")
print(f"Ergebnis der 2. Addition: {erg2}")
print("---------------")

if erg1 == erg2:
    print("Die Ergebnisse sind identisch.")
else:
    print("Die Ergebnisse sind nicht identisch.")

