import random

geheimzahl = [random.randint(0, 9) for _ in range(4)]
versuche = 0
erraten = False

while erraten == False:
    z = []
    versuche += 1
    for i in range(4):
        zahl = int(input(f"-Bitte gib die {i+1}. Zahl ein: "))
        z.append(zahl)
    print("--------------------")
    richtig = 0
    for i in range(4):
        if z[i] == geheimzahl[i]:
            print(f"Die {i + 1}. geheime Zahl wurde erraten!")
            richtig += 1
        elif z[i] > geheimzahl[i]:
            print(f"Die {i + 1}. geheime Zahl ist kleiner.")
        else:
            print(f"Die {i + 1}. geheime Zahl ist größer.")
    print("--------------------")
    if richtig == 4:
        erraten = True
        print(f"Du hast den Code geknackt, er lautet {z}")
        print(f"Dafür hast du {versuche} Versuche gebraucht.")
    else:
        print("Versuche es nochmal!")