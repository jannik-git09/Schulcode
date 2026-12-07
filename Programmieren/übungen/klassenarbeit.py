spieler = {}

def neuer_spieler(name):
    if name in spieler:
        return "Spieler schon vorhanden!"
    spieler[name] = 0
    return "Spieler wurde erfolgreich eingetragen!"

def ausgabe_liste(dict):
    print("===== ERGEBNIS =====")
    print()
    nummer = 1
    for name in spieler:
        print(f"{nummer}. {name}: {spieler[name]}")
        nummer += 1

def sieg_eintragen(name):
    if name in spieler:
        spieler[name] += 1
        return True
    else:
        return False

def spieler_loeschen(name):
    if name in spieler:
        del spieler[name]
        print(f"Der Spieler {name} wurde erfolgreich gelöscht")
    else:
        print(f"Der Spieler {name} ist nicht vorhanden. Aktuelles Dictionary: {list(spieler.keys())})")

def main():
    print("===== SPIELER HINZUFÜGEN =====")
    print(neuer_spieler("Ben"))
    print(neuer_spieler("Sandra"))
    print()
    print("===== SIEGE EINTRAGEN =====")
    if sieg_eintragen("Sandra"):
        print("Sieg für Sandra wurde eingetragen.")
    else:
        print("Sandra ist nicht vorhanden.")

    if sieg_eintragen("Ben"):
        print("Sieg für Ben wurde eingetragen.")
    else:
        print("Ben ist nicht vorhanden.")

    if sieg_eintragen("Sandra"):
        print("Sieg für Sandra wurde eingetragen.")
    else:
        print("Sandra ist nicht vorhanden.")

    if sieg_eintragen("Anna"):
        print("Sieg für Anna wurde eingetragen.")
    else:
        print("Anna ist nicht vorhanden.")
    print()
    ausgabe_liste(spieler)

main()