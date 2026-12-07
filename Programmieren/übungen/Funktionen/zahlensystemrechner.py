def zahlensystemrechner(ausgangszahl, zahlensystem):
    neuezahl= ""
    while ausgangszahl != 0:
        neuezahl = str(ausgangszahl % zahlensystem) + neuezahl
        ausgangszahl = ausgangszahl// zahlensystem
    return neuezahl

def main():
    ausgangzahl = int(input("Wie lautet die Ausgangzahl: "))
    zahlensystem = int(input("In welchem Zahlnsytem möchtest du rechnen: "))
    neuezahl = zahlensystemrechner(ausgangzahl, zahlensystem)
    print(neuezahl)

main()