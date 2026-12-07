from spieler import Spieler
from gegner import Feind
import random


def setup():
    '''Hier den Namen und die Rolle des Spielers einlesen'''
    name = input("Welcher Name soll später auf deinem Grabstein stehen? ").lower()
    rolle = input("Wähle eine Rolle aus (Kämpfer, Bogenschuetze oder Magier): ")

    # Ein Objekt des Spielers mit den Werten anlegen
    meinSpieler = Spieler(name, rolle)

    # Ein Feind-Objekt anlegen
    meinGegner = Feind(name, rolle)

    # Daten beider Objekte ausgeben
    print("\n--- SPIELSTART ---")
    print(meinSpieler.getStatus())
    print(meinGegner.getStatus())
    print("------------------\n")

    # Eigentliche Spiellogik
    while True:
        # Spieler wählt per Eingabe was er tun möchte
        eingabe = input("Möchtest du [Kämpfen(1) / Status anzeigen(2) / Heilen(3)]: ").lower()

        # Fallunterscheidung
        if eingabe == "1" or eingabe == "kämpfen":
            meinSpieler.angreifen(meinGegner)

            if meinGegner.getLebenspunkte() <= 0:
                meinGegner.sterben()
                break

            # Feind schlägt mit 50% Wahrscheinlichkeit zurück (nur wenn er noch lebt!)
            ergebnis = random.choice([0, 1])
            if ergebnis == 1:
                print("Der Feind holt zum Gegenschlag aus!")
                print(meinGegner.angreifen(meinSpieler))

                if meinSpieler.getLebenspunkte() <= 0:
                    meinSpieler.sterben()
                    break
            else:
                print("Der Feind zögert und greift diesmal nicht an.")

        elif eingabe == "2" or eingabe == "status anzeigen":
            print("--- AKTUELLER STATUS ---")
            print(meinSpieler.getStatus())
            print(meinGegner.getStatus())
            print("------------------------")

        elif eingabe == "3" or eingabe == "heilen":
            meinSpieler.heilen()

        else:
            print("Ungültige Eingabe! Bitte wähle 1, 2 oder 3.")


setup()
