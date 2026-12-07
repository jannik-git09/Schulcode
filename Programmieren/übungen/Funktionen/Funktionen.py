def aufgabe1():
    zahl1 = int(input("Gib mir die 1.Zahl: "))
    zahl2 = int(input("Gib mir die 2.Zahl: "))
    diff = zahl1 - zahl2
    print(f"Die Differenz ist {diff}")

def aufgabe2():
    zahl1 = float(input("Gib mir die 1.Zahl: "))
    zahl2 = float(input("Gib mir die 2.Zahl: "))
    zahl3 = float(input("Gib mir die 3.Zahl: "))
    erg = (zahl1 + zahl2) * zahl3
    print(f"Das Ergebniss der Rechnung ist {erg}")

def aufgabe3():
    z = []
    for i in range(4):
        zahl = float(input(f"Bitte gib die {i + 1}. Zahl ein: "))
        z.append(zahl)
    durch = sum(z) / len(z)
    print(f"Der Durchschnitt ist {durch}")

def aufgabe4():
    u = float(input("Gib die Spannung in Volt ein: "))
    a = float(input("Gib die Stromstärke in Ampere ein: "))
    o = u / a
    p = u * a
    print(f"Der elektrische Wiederstand R beträgt {o} Ohm.")
    print(f"Die elektrische Leistung P beträgt {p} Watt.")

def aufgabe5():
    divident = int(input("Gib mir den Divident: "))
    divisor = int(input("Gib mir den Divisor: "))
    erg = divident % divisor
    print(f"Das Ergebniss von {divident} modulo {divisor} ist {erg}.")

def aufgabe6():
    listenpreis = float(input("Was ist der Listenpreis in Euro: "))
    liferantenrabatt = float(input("Was ist der Lieferantenrabatt in Prozent: ")) /100
    einkaufspreis = listenpreis - (listenpreis * liferantenrabatt)
    print(f"Der Einkaufspreis mit Lieferantenrabatt beträgt {einkaufspreis} Euro")

def main():
    aufgabe = int(input("Welche Aufgabe möchtest du probieren? "))
    if aufgabe == 1:
        aufgabe1()
    elif aufgabe == 2:
        aufgabe2()
    elif aufgabe == 3:
        aufgabe3()
    elif aufgabe == 4:
        aufgabe4()
    elif aufgabe == 5:
        aufgabe5()
    elif aufgabe == 6:
        aufgabe6()
    else:
        print("Diese Aufgabe gibt es nicht.")
        main()
main()
