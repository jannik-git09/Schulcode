import random

geheime_zahl_1 = random.randint(0, 9)
geheime_zahl_2 = random.randint(0, 9)
geheime_zahl_3 = random.randint(0, 9)
geheime_zahl_4 = random.randint(0, 9)

versuche = 0

erraten1 = False
erraten2 = False
erraten3 = False
erraten4 = False

while erraten1 == False or erraten2 == False or erraten3 == False or erraten4 == False:
    versuche += 1

    zahl1 = int(input("Bitte gib die 1. Zahl ein: "))
    zahl2 = int(input("Bitte gib die 2. Zahl ein: " ))
    zahl3 = int(input("Bitte gib die 3. Zahl ein: "))
    zahl4 = int(input("Bitte gib die 4. Zahl ein: "))

    if geheime_zahl_1 == zahl1:
        print("---------------------------------")
        print("Zahl1 wurde erraten")
        erraten1 = True
    else:
        if geheime_zahl_1 > zahl1:
            print("---------------------------------")
            print("Die geheime Zahl ist größer")

        else:
            print("---------------------------------")
            print("Die geheime Zahl ist kleiner")


    if geheime_zahl_2 == zahl2:
        print("Zahl2 wurde erraten")
        erraten2 = True
    else:
        if geheime_zahl_2 > zahl2:
            print("Die geheime Zahl ist größer")

        else:
            print("Die geheime Zahl ist kleiner")


    if geheime_zahl_3 == zahl3:
        print("Zahl3 wurde erraten")
        erraten3 = True
    else:
        if geheime_zahl_3 > zahl3:
            print("Die geheime Zahl ist größer")
        else:
            print("Die geheime Zahl ist kleiner")


    if geheime_zahl_4 == zahl4:
        print("Zahl4 wurde erraten")
        print("---------------------------------")
        erraten4 = True
    else:
        if geheime_zahl_4 > zahl4:
            print("Die geheime Zahl ist größer")
            print("---------------------------------")
        else:
            print("Die geheime Zahl ist kleiner")
            print("---------------------------------")

print("soviele Versuche hast du gebraucht:",versuche)
print("Der geheime Code lautuet" ,zahl1,zahl2,zahl3,zahl4)






