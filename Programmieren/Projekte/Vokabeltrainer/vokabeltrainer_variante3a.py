import random
import sqlite3

conn = sqlite3.connect("vokabeltrainer.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS vokabeltrainer (
    deutsch TEXT,
    englisch TEXT
)
""")

conn.commit()

name = input("What is your name? ")
print()

woerterbuch = {"Apfel": "apple"}

cursor.execute(
    "SELECT deutsch, englisch FROM vokabeltrainer"
)

for deutsch, englisch in cursor.fetchall():
    woerterbuch[deutsch] = englisch


def trainer(name, woerterbuch):
    zaehler = 0
    woerter = 0

    def auswahl():
        print("\n" + "=" * 40)
        print("📚 VOCABULARY TRAINER")
        print("=" * 40)
        print("1. Wort hinzufügen")
        print("2. Vokabeln trainieren")
        print("3. Wörterbuch anzeigen")
        print("4. Statistik anzeigen")
        print("5. Vokabel löschen")
        print("6. Beenden")
        print("=" * 40)

        return int(input("Auswahl: "))

    def vokabel_eingabe():
        while True:
            print("\n" + "=" * 40)
            print("➕ NEUE VOKABEL HINZUFÜGEN")
            print("=" * 40)

            while True:
                schluessel = input("Deutsch : ").strip()

                if not schluessel:
                    print("⚠ Bitte ein Wort eingeben.")
                    continue

                if any(char.isdigit() for char in schluessel):
                    print("⚠ Zahlen sind nicht erlaubt.")
                    continue

                break

            while True:
                wert = input("Englisch: ").strip()

                if not wert:
                    print("⚠ Bitte ein Wort eingeben.")
                    continue

                if any(char.isdigit() for char in wert):
                    print("⚠ Zahlen sind nicht erlaubt.")
                    continue

                break

            if schluessel in woerterbuch and woerterbuch[schluessel] == wert:
                print("\n⚠ Diese Vokabel existiert bereits.")
            else:
                woerterbuch[schluessel] = wert

                cursor.execute(
                    "INSERT INTO vokabeltrainer (deutsch, englisch) VALUES (?, ?)",
                    (schluessel, wert)
                )
                conn.commit()

                print("\n✅ Vokabel erfolgreich hinzugefügt.")

            andere = input("Wenn du eine weitere Vokabel hinzufügen willst drücke Enter, sonst schreibe x: ")
            if andere == "x":
                print("=" * 40)
                break

            print("=" * 40)

    def vokabel_trainieren(zaehler, woerter):
        print("\n" + "=" * 40)
        print("🎯 VOKABELTRAINING")
        print("=" * 40)

        vokabeltrainieren_woerterbuch = woerterbuch.copy()

        while True:

            if not vokabeltrainieren_woerterbuch:
                print("🎉 Alle Vokabeln wurden richtig beantwortet!")
                return zaehler, woerter

            random_key = random.choice(
                list(vokabeltrainieren_woerterbuch.keys())
            )

            antwort = input(f"Übersetze '{random_key}': ")

            if antwort.lower() == woerterbuch[random_key].lower():
                print("\n✅ Richtig!")
                zaehler += 1

                del vokabeltrainieren_woerterbuch[random_key]

            else:
                print("\n❌ Falsch!")
                print(f"Richtige Lösung: {woerterbuch[random_key]}")

            woerter += 1

            weiter = input("Für ein weiteres Wort Enter drücken, sonst schreibe x: ")

            if weiter.lower() == "x":
                print("=" * 40)
                return zaehler, woerter
            print("=" * 40)


    def woerterbuch_anzeigen():
        print("\n" + "=" * 40)
        print("📖 WÖRTERBUCH")
        print("=" * 40)

        for deutsch, englisch in woerterbuch.items():
            print(f"{deutsch:<15} ➜ {englisch}")

        print("=" * 40)

    def show_statistic(zaehler, woerter):
        print("\n" + "=" * 40)
        print("📊 STATISTIK")
        print("=" * 40)

        print(f"Richtig beantwortet : {zaehler}")
        print(f"Gesamt beantwortet  : {woerter}")

        if woerter > 0:
            quote = zaehler / woerter * 100
            print(f"Erfolgsquote        : {round(quote, 2)} %")
        else:
            print("Erfolgsquote        : Noch keine Daten")

        print("=" * 40)

    def vokabel_loeschen():
        while True:
            print("\n" + "=" * 40)
            print("[-] VOKABEL LÖSCHEN")
            print("=" * 40)

            print("Vorhandene Wörter:")

            for wort in woerterbuch:
                print(f"- {wort}")

            print()

            wort = input("Welches Wort soll gelöscht werden? ")

            if wort in woerterbuch:
                del woerterbuch[wort]

                cursor.execute(
                    "DELETE FROM vokabeltrainer WHERE deutsch = ?",
                    (wort,)
                )
                conn.commit()

                print(f"\n[OK] '{wort}' wurde gelöscht.")

            else:
                print(f"\n[WARN] '{wort}' wurde nicht gefunden.")

            weiter = input("Wenn du weiter löschen willst drücke Enter, sonst schreibe x: ")
            if weiter == "x":
                print("=" * 40)
                break
            print("=" * 40)

    print("=" * 40)
    print(f"👋 Willkommen {name}")
    print("📚 Vocabulary Trainer")
    print("=" * 40)

    while True:
        try:
            ergebnis = auswahl()

            if ergebnis == 1:
                vokabel_eingabe()
                input("\nEnter drücken zum Fortfahren...")

            elif ergebnis == 2:
                zaehler, woerter = vokabel_trainieren(zaehler, woerter)
                input("\nEnter drücken zum Fortfahren...")

            elif ergebnis == 3:
                woerterbuch_anzeigen()
                input("\nEnter drücken zum Fortfahren...")

            elif ergebnis == 4:
                show_statistic(zaehler, woerter)
                input("\nEnter drücken zum Fortfahren...")

            elif ergebnis == 5:
                vokabel_loeschen()
                input("\nEnter drücken zum Fortfahren...")

            elif ergebnis == 6:
                print("\n👋 Der Vokabeltrainer wird beendet.")
                break

            else:
                print("\n⚠ Bitte eine Zahl zwischen 1 und 6 eingeben.")

        except ValueError:
            print("\n⚠ Bitte nur Zahlen eingeben.")


trainer(name, woerterbuch)
conn.close()