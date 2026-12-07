kaffeeliste = {}
teeliste = {}
softdrinks = {}


def personen_hinzufuegen():
    while True:
        print()
        name = input("Wie heißt die Person, die hinzugefügt werden soll: ").lower()

        if name in kaffeeliste:
            print(f"{name} ist bereits vorhanden.")
        else:
            print(f"{name} wurde erfolgreich hinzugefügt.")
            kaffeeliste[name] = 0
            teeliste[name] = 0
            softdrinks[name] = 0

        print("---------------")
        weiterer_name = int(input("Willst du eine weitere Person hinzufügen ja(1)/nein(0): "))
        print("---------------")
        if weiterer_name == 0:
            return




def getraenke_eingeben():
    print()
    while True:
        if len(kaffeeliste) == 0 and len(teeliste) == 0 and len(softdrinks) == 0:
            print("Bevor du Getränke eingeben kannst musst du zuerst die Person der Getränkeliste hinzufügen!")
            input("Drücke Enter ....")
            break
        while True:
            print()
            sicherung = int(input("Willst du ein Getränk eingeben(1), sonst (0)"))
            print()
            if sicherung == 0:
                return
            
            print(f"Mögliche Namen: {kaffeeliste.keys()}")
            name = input("Wie ist dein Name: ").lower()

            if name not in kaffeeliste:
                print("Der Name wurde nicht gefunden! Neue Personen müssen zuerst hinzugefügt werden.")
                print("----------------")
                anderer_name = int(input("Willst du einen anderen Namen eingeben ja(1)/nein(0): "))
                if anderer_name == 0:
                    break
                print("----------------")

            else:
                break

        # Getränk abfragen
        while True:
            getraenk = input(f"Welches Getränk hat {name} getrunken (Kaffee / Tee / Softdrink): ").lower()

            if getraenk == "kaffee":
                kaffeeliste[name] += 1

            elif getraenk == "tee":
                teeliste[name] += 1

            elif getraenk == "softdrink":
                softdrinks[name] += 1

            else:
                print("Dieses Getränk ist nicht bekannt.")

            print("--------------")
            weiter = input("Weiteres Getränk erfassen? (j/n): ").lower()

            if weiter != "j":
                break


def uebersicht():
    print("\n===== Getränkestatistik =====")

    print("Kaffeeliste:")
    for person in kaffeeliste:
        print(f"{person}: {kaffeeliste[person]}")
    print()
    print("Teeliste:")
    for person in teeliste:
        print(f"{person}: {teeliste[person]}")
    print()
    print("Softdrinks:")
    for person in softdrinks:
        print(f"{person}: {softdrinks[person]}")

    print()
    input("Drücke Enter .....")


# Hauptprogramm
while True:
    print("===== Getränkeerfassung =====")
    print("1 - Person hinzufügen")
    print("2 - Getränk erfassen")
    print("3 - Übersicht anzeigen")
    print("4 - Beenden")

    try:
        auswahl = int(input("Auswahl: "))
    except ValueError:
        print("Bitte eine Zahl eingeben!\n")
        continue

    if auswahl == 1:
        personen_hinzufuegen()

    elif auswahl == 2:
        getraenke_eingeben()

    elif auswahl == 3:
        uebersicht()

    elif auswahl == 4:
        print("Programm beendet.")
        break

    else:
        print("Ungültige Auswahl!")

    print()