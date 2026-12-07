def gewichtsunterschied(gewichtSichernder, gewichtKletterer):
    """
    soll den Gewichtsunterschied berrechenen

    :param gewichtSichernder:
    :param gewichtKletterer:
    :type: float

    :return: gewichtsunterschied
    :rtype: int
    """

    if gewichtSichernder < gewichtKletterer:
        differenz = gewichtKletterer - gewichtSichernder
        unterschied = differenz / gewichtSichernder * 100
    elif gewichtSichernder > gewichtKletterer:
        differenz = gewichtSichernder - gewichtKletterer
        unterschied = differenz / gewichtKletterer * 100
    else:
        unterschied = 0

    print(f"Gewicht der sichernden Person: {gewichtSichernder}")
    print(f"Gewicht der kletternden Person: {gewichtKletterer}")
    print(f"Der Gewichtsunterschied beträgt {round(unterschied, 2)}%")
    print("---------------")

    return unterschied

def sicherheitKlettern(unterschied, art):
    """
    Bestimmt ob das Sichern gefahrlos möglich ist oder nicht

    :param unterschied: gewichtsunterschied in Prozent
    :type: float

    :param art: toprope oder vorstieg oder beides
    :type: int

    :return: True or False
    :rtype: bool
    """

    if art == 1:
        if unterschied > 20:
            return False
        else:
            return True
    elif art == 2:
        if unterschied > 15:
            return False
        else:
            return True
    elif art == 0:
        if unterschied > 15:
            return False
        else:
            return True

def main():
    """
    Gibt bekannt was die Sichernde Person klettern darf

    :return: ausgabe was man klettern darf
    :rtype: string
    """

    gewichtSichernder = float(input("Wie schwer ist der Sichernde: "))
    gewichtKletterer = float(input("Wie schwer ist der Kletterer: "))
    art = int(input("Klettert ihr im Toprope(1) oder im Vorstieg(2) oder wollt ihr beides Klettern(0): "))
    print("---------------")

    unterschied = gewichtsunterschied(gewichtSichernder, gewichtKletterer)

    sicherheit_toprope = sicherheitKlettern(unterschied, 1)
    sicherheit_vorstieg = sicherheitKlettern(unterschied, 2)
    sicherheit_beides = sicherheitKlettern(unterschied, 0)

    if sicherheit_beides:
        print("Die sichernde Person kann im Toprope und im Vorstieg klettern")
    elif sicherheit_toprope:
        print("Die sichernde Person kann im Toprope klettern")
    elif sicherheit_vorstieg:
        print("Die sichernde Person kann im Vorstieg klettern")
    else:
        print("Die sichernde Person darf garnicht sichern")


main()