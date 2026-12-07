import random

def wuerfeln():
    return random.randint(1, 6)

def uebersicht(sp1, sp2):
    print("--Spielübersicht--")
    print("Spieler1", sp1)
    print("Spieler2", sp2)
    print("---------------")

def main():
    anzahl = int(input("Wie oft wollt ihr würfeln?"))
    anzahl1 = anzahl
    tauschen = int(input("Welcher Spieler soll anfangen? Spieler 1(0) oder Spieler 2(1): "))
    print("----------")
    augenzahl = 0

    sp1 = []
    sp2 = []

    for i in range(0, anzahl):
        sp1.append(str(i+1))
        sp2.append(str(i+1))

    uebersicht(sp1, sp2)

    while anzahl != 0 or anzahl1 != 0:
        if tauschen == 0:
            print("===============")
            print(f"Noch {anzahl} Würfe Spieler 1!")
            print("Spieler 1 fängt an")
            augenzahl = wuerfeln()
            auswahl = int(input(f"Du hast eine {augenzahl} gewürfelt. An welche Stelle der Tabelle willst du deine Zahl setzten: "))
            if type(sp1[auswahl -1]) == str:
                sp1[auswahl-1] = augenzahl * int(sp1[auswahl -1])
            elif type(sp1[auswahl -1]) == int:
                auswahl = int(input("Deine Auswahl ist bereits mit einer anderen Auswahl belegt. Beachte, dass die Stellen ohne Strich schon belegt sind! Bitte wähle eine andere Stelle: "))
                sp1[auswahl-1] = augenzahl * int(sp1[auswahl -1])
            print()
            uebersicht(sp1, sp2)
            tauschen = 1
            anzahl -=1
            print("===============")
            print()

        elif tauschen == 1:
            print("===============")
            print(f"Noch {anzahl1} Würfe Spieler 2!")
            print("Spieler 2 ist an der Reihe")
            augenzahl = wuerfeln()
            auswahl = int(input(
            f"Du hast eine {augenzahl} gewürfelt. An welche Stelle der Tabelle willst du deine Zahl setzten: "))
            if type(sp2[auswahl -1]) == str:
                sp2[auswahl-1] = augenzahl * int(sp2[auswahl -1])
            elif type(sp2[auswahl -1]) == int:
                auswahl = int(input("Deine Auswahl ist bereits mit einer anderen Auswahl belegt. Beachte, dass die Stellen ohne Strich schon belegt sind! Bitte wähle eine andere Stelle: "))
                sp2[auswahl-1] = augenzahl * int(sp2[auswahl -1])
            print()
            uebersicht(sp1, sp2)
            tauschen = 0
            anzahl1 -= 1
            print("===============")
            print()

    punkte1 = 0
    punkte2 = 0

    for i in sp1:
        punkte1 += int(i)
    for i in sp2:
        punkte2 += int(i)

    if punkte1 > punkte2:
        print(f"Spieler 1 hat mit {punkte1} Punkten gewonnen.")
    else:
        print(f"Spieler 2 hat mit {punkte2} Punkten gewonnen.")

main()


