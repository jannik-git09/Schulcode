import random

def wuerfeln():
    return random.randint(1, 6)

def summe_berrechnen_10():
    summe = 0
    for i in range(10):
        summe += wuerfeln()
    return summe

def summe_berrechnen_input(wuerfelanzahl):
    summe = 0
    for i in range(wuerfelanzahl):
        wert = wuerfeln()
        summe += wert
        if wert == 1:
            summe = 0
        elif wert == 6:
            summe *= 2
    return summe



def main():
    auswahl = int(input("Welche berrechnung möchtest du durchführen 10 Würfe(0) odere selbst bestimmung(1): "))
    if auswahl == 0:
        print(f"10mal würfle: {summe_berrechnen_10()}")
    elif auswahl == 1:
        wuerfelanzahl = int(input("Wie oft soll gewürfelt werden? "))
        print(summe_berrechnen_input(wuerfelanzahl))

main()