import random
def wuerfeln():
    """
    Funktion gibt die augenzahl eines Würfel wurf zurück

    :return: augenzahl
    :rtype: int
    """
    return random.randint(1, 6)

def spieler1(gesamtpunkte1, tauschen):
    """
    Funktion macht den Rundenablauf für spieler 1

    :param gesamtpunkte1: definierte Gesamtpunkte für den Sieg
    :type gesamtpunkte1: int

    :param tauschen: veriabel für die Reihenfolge wer an der Reihe
    :type tauschen: int

    :return: gesamtpunkte1, tauschen
    :rtype: int

    """
    weiter = "ja"
    rundenpunkte = 0
    while weiter != "nein":
        augenzahl = wuerfeln()
        rundenpunkte += augenzahl
        print("--Rundenübersicht Spieler1--")
        print(f"Spieler1 Auge: {augenzahl}")
        print(f"Spieler1 Runde: {rundenpunkte}")
        print("----------")

        if gesamtpunkte1 + rundenpunkte >= 20:
            gesamtpunkte1 += rundenpunkte
            return gesamtpunkte1, tauschen
        if augenzahl == 6:
            rundenpunkte = 0
            tauschen = 1
            return gesamtpunkte1, tauschen
        else:
            weiter = input("Willst du weiter Würfeln: ")
            print("----------")
            if weiter.lower() == "nein":
                tauschen = 1
                gesamtpunkte1 += rundenpunkte
                return gesamtpunkte1, tauschen

def spieler2(gesamtpunkte2, tauschen):
    """
    Funktion macht den Rundenablauf für spieler 2

    :param gesamtpunkte2: definierte Gesamtpunkte für den Sieg
    :type gesamtpunkte2: int

    :param tauschen: veriabel für die Reihenfolge wer an der Reihe
    :type tauschen: int

    :return: gesamtpunkte2, tauschen
    :rtype: int
    """
    weiter = "ja"
    rundenpunkte = 0
    while weiter != "nein":
        augenzahl = wuerfeln()
        rundenpunkte += augenzahl
        print("--Rundenübersicht Spieler2--")
        print(f"Spieler2 Auge: {augenzahl}")
        print(f"Spieler2 Runde: {rundenpunkte}")
        print("----------")

        if gesamtpunkte2 + rundenpunkte >= 20:
            gesamtpunkte2 += rundenpunkte
            return gesamtpunkte2, tauschen
        if augenzahl == 6:
            rundenpunkte = 0
            tauschen = 0
            return gesamtpunkte2, tauschen
        else:
            weiter = input("Willst du weiter Würfeln: ")
            print("----------")
            if weiter.lower() == "nein":
                tauschen = 0
                gesamtpunkte2 += rundenpunkte
                return gesamtpunkte2, tauschen


def main():
    """
    Die Funktion macht das Spielgescheen möglich, sie macht den Spielablauf und die Gewinnabfragen. Außerdem ist sie dafür zuständig, die Spielregeln zu erklären.
    :return: tauschen
    :rtype: int
    Tauschen wird zurückgegeben, um zu bestimmen wer gerade gewonnen hat.
    """
    gesamtpunkte1 = 0
    gesamtpunkte2 = 0
    tauschen = 0
    print("Herzlich Wilkommen bei dem Spiel Böse6 :)")
    print("Das Ziel des Spiel ist es, 20 Gesamtpunkte zu erreichen bevor es dein Gegner tut!")
    print("Aber aufgepasst! Du kannst zwar so oft würfeln wir du willst, aber falls du dich überschätzt und eine 6 würfeln solltest, werden deine Rundenpunkte auf 0 gesetzt und dein Gegner ist an der Reihe. Viel Erfolg!")
    print("----------")
    start = int(input("Welcher Spieler soll anfangen? Spierler 1(0) oder Spieler 2(1):" ))
    if start == 0:
        print("Spieler 1 sollte anfangen")
        print("----------")
        wuerf = input("Zum würfeln eine Taste drücken: ")
        gesamtpunkte1, tauschen = spieler1(gesamtpunkte1, tauschen)
        print("--Spielübersicht--")
        print(f"Spieler1 Gesamt: {gesamtpunkte1}, noch {20 - gesamtpunkte1} Punkte bis zum Sieg!")
        print(f"Spieler2 Gesamt: {gesamtpunkte2}, noch {20 - gesamtpunkte2} Punkte bis zum Sieg!")
        print("----------")
    elif start == 1:
        print("Spieler 2 sollte anfangen")
        print("----------")
        wuerf = input("Zum würfeln eine Taste drücken: ")
        gesamtpunkte2, tauschen = spieler2(gesamtpunkte2, tauschen)
        print("--Spielübersicht--")
        print(f"Spieler1 Gesamt: {gesamtpunkte1}, noch {20 - gesamtpunkte1} Punkte bis zum Sieg!")
        print(f"Spieler2 Gesamt: {gesamtpunkte2}, noch {20 - gesamtpunkte2} Punkte bis zum Sieg!")
        print("----------")

    while True:
        if tauschen == 0:
            wuerf = input("Spieler1 ist an der Reihe! Zum würfeln eine Taste drücken: ")
            gesamtpunkte1, tauschen = spieler1(gesamtpunkte1, tauschen)
            print("--Spielübersicht--")
            print(f"Spieler1 Gesamt: {gesamtpunkte1}, noch {20 - gesamtpunkte1} Punkte bis zum Sieg!")
            print(f"Spieler2 Gesamt: {gesamtpunkte2}, noch {20 - gesamtpunkte2} Punkte bis zum Sieg!")
            print("----------")
            if gesamtpunkte1 >= 20:
                print("Spieler 1 hat gewonnen!")
                print("----------")
                return tauschen

        elif tauschen == 1:
            wuerf = input("Spieler2 ist an der Reihe! Zum würfeln eine Taste drücken: ")
            gesamtpunkte2, tauschen = spieler2(gesamtpunkte2, tauschen)
            print("--Spielübersicht--")
            print(f"Spieler1 Gesamt: {gesamtpunkte1}, noch {20 - gesamtpunkte1} Punkte bis zum Sieg!")
            print(f"Spieler2 Gesamt: {gesamtpunkte2}, noch {20 - gesamtpunkte2} Punkte bis zum Sieg!")
            print("----------")
            if gesamtpunkte2 >= 20:
                print("Spieler 2 hat gewonnen!")
                print("----------")
                return tauschen

main()