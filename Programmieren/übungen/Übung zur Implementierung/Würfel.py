import random
versuche = 0
sechs = True
seiten = int(input("Wie viele Seiten soll der Würfel haben: "))
zahl = int(input("Was ist die gewünschte Zahl: "))
while sechs == True:
    versuche += 1
    if sechs == True:
        wuerfel = random.randint(1, seiten)
        if wuerfel == zahl:
            print(f"Herzlichen Glückwunsch du hast {versuche} Versuche gebraucht!")
            print("--------------------")
            sechs = False
        else:
            print(f"Die gewürfelte Zahl war eine {wuerfel}")
            print("--------------------")

