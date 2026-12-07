def geradeListe():
    startwert = int(input("startwert: "))
    eintraege = int(input("eintraege: "))
    liste = []
    for i in range(startwert, startwert + eintraege*2):
        if i % 2 == 0:
            liste.append(i)
    print(liste)

def palindrome():
    wort = input("Gib einen Namen ein: ")
    liste = []
    for e in wort:
        liste.append(e)
    print(liste)
    for i in range(0, len(liste)//2):
        extra = liste[i]
        liste[i] = liste[len(liste) - i - 1]
        liste[len(liste) - i - 1] = extra
    return liste


def additionlist():
    liste = []
    for i in range(int(input("Wie viele Zahlen willst du der Liste hinzufügen: "))):
        liste.append(int(input(f"Gib die {i+1}. Zahl ein: ")))
        print(liste)
    summe = 0
    for i in liste:
        summe += liste[i]
    return summe


def multiplicationlist():
    liste = []
    for i in range(int(input("Wie viele Zahlen willst du der Liste hinzufügen: "))):
        liste.append(int(input(f"Gib die {i+1}. Zahl ein: ")))
    summe = 0
    for i in liste:
        summe *= liste[i]
    return summe


def zahlentfernenlist():
    liste = []
    for i in range(int(input("Wie viele Zahlen willst du der Liste hinzufügen: "))):
        liste.append(int(input(f"Gib die {i + 1}. Zahl ein: ")))
    print(liste)
    kleinste = liste[0]
    groeßte = liste[0]
    for i in range(len(liste)-1):
        if kleinste > liste[i+1]:
            kleinste = liste[i+1]
        if groeßte < liste[i+1]:
            groeßte = liste[i+1]
    liste.remove(groeßte)
    liste.remove(kleinste)
    return liste


def doppeltgemoppelt():
    liste = []
    neueListe = []
    for i in range(int(input("Wie viele Zahlen willst du der Liste hinzufügen: "))):
        liste.append(int(input(f"Gib die {i + 1}. Zahl ein: ")))
    print(neueListe)
    for i in liste:
        if i not in neueListe:
            neueListe.append(i)
    return neueListe


def partnervermittelung():
    personA = [True, False, False]
    personB = [False, True, False]
    if len(personA) != len(personB):
        return 0

    gleich = 0
    for i in range(len(personA)):
        if personA[i] == personB[i]:
            gleich += 1

    prozent = (gleich/len(personA))*100
    return int(prozent)



def eanberechnung():
    ean = input("Bitte geben sie die 12-stellige EAN an: ")
    while True:
        if len(ean) != 12:
            ean = input("Länge ist ungültig! Bitte geben sie eine -12-stellige EAN an: ")
        else:
            break

    print(f"EAN-Nummer: {ean}")
    neue_ean = ""
    for i in range(len(ean)):
        if i % 2 == 0:
            neue_ean += "1"
        else:
            neue_ean += "3"

    print(f"Gewichtung: {neue_ean}")

    produkt = ""
    summe = 0
    for i in range(len(ean)):
        summe += int(ean[i]) * int(neue_ean[i])
        produkt += str((int(ean[i]) * int(neue_ean[i])))
        produkt += " "
    print(f"Produkt: {produkt}")
    print(f"Summe: {summe}")

    pruefziffer = ((summe + 9)//10)*10 - summe
    print(f"Pruefziffer: {pruefziffer}")
    return ean, neue_ean, produkt, summe, pruefziffer



#geradeListe()

#print(palindrome())

#print(f"Das Ergebnis der Addition ist {additionlist()}")

#print(f"Das Ergebnis der Multiplikation ist {multiplicationlist()}")

print(zahlentfernenlist())

#print(doppeltgemoppelt())

#print(f"Übereinstimmung: {partnervermittelung()}%")

#eanberechnung()

















