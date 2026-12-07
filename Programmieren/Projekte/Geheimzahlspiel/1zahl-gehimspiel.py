import random

geheime_zahl_1 = random.randint(0, 9)
versuche = 0
erraten = False

while erraten == False:
    zahl1 = int(input("Bitte geben sie eine Zahl ein."))
    versuche += 1
    if geheime_zahl_1 == zahl1:
        print("Zahl1 wurde erraten")
        erraten = True
    else:
        if geheime_zahl_1 > zahl1:
            print("Die geheime Zahl ist größer")
        else:
            print("Die geheime Zahl ist kleiner")
