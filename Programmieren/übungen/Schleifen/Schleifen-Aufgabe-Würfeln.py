import random

def wuerfeln():
    return random.randint(1, 6)

def aufgabe1():
    zaehler = 0
    anzahl = 0

    while True:
        anzahl += 1
        augenzahl = wuerfeln()
        if augenzahl == 6:
            zaehler += 6
            return anzahl
        else:
            zaehler += augenzahl

def aufgabe2():
    zaehler = 0
    for i in range(10):
        zaehler += wuerfeln()
    return zaehler

def aufgabe3():
    zaehler = 0
    while True:
        augenzahl = wuerfeln()
        if augenzahl == 4 or augenzahl == 5:
            zaehler += augenzahl
            return zaehler
        elif zaehler > 10:
            zaehler += augenzahl
            return zaehler
        zaehler += augenzahl

def aufgabe4():
    anzahl = 0
    zaehler = 0
    letzter_wurf = 0
    weiter = input("Möchtest du würfel(ja) oder nicht(nein): ")
    while anzahl < 8 and weiter == "ja":
        augenzahl = wuerfeln()
        print(f"Du hast eine {augenzahl} gewürfelt.")
        print("---------------")
        anzahl += 1

        if augenzahl == 1:
            print("Leider wurde eine 1 gewürfelt und die Bedinung erfüllt, wodurch das Programm wird beendet.")
            zaehler += augenzahl
            return zaehler, anzahl
        elif augenzahl == letzter_wurf:
            print(f"Leider waren die Letzten beiden Würfe gleich, letzer Wurf: {letzter_wurf} und neuer Wurf: {augenzahl}, wodurch das Programm beendet wird.")
            return zaehler, anzahl

        zaehler += augenzahl
        letzter_wurf = augenzahl
        weiter = input("Möchtest du eine weiteren Wurf wagen(ja/nein): ")
        if weiter == "nein":
            return zaehler, anzahl




def main():
    #print(f"Summe von solange Würfel bis 6: {aufgabe1()}")
    #print(f"Summe von 10mal Würfel: {aufgabe2()}")
    #print(f"Summe von Würfel bis Bedingugen erfüllt: {aufgabe3()}")
    print(f"----------")
    z, a = aufgabe4()
    print(f"Die Summe und Anzahl der Würfe, solange Bedingungen erfüllt sind! Anzahl Würfe: {a}, Summe: {z}")

main()

