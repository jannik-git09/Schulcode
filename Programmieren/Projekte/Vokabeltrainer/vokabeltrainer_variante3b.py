import sqlite3
import random
import tkinter as tk

conn = sqlite3.connect("vokabeltrainer.db")
cursor = conn.cursor()

cursor.execute(""" 
CREATE TABLE IF NOT EXISTS vokabeltrainer (
    deutsch TEXT,
    englisch TEXT
)
""")

conn.commit()

woerterbuch = {"apfel": "apple"}

cursor.execute("SELECT deutsch, englisch FROM vokabeltrainer")

for deutsch, englisch in cursor.fetchall():
    woerterbuch[deutsch.lower()] = englisch.lower()

zaehler = 0
woerter = 0
benutzername = ""

fenster = tk.Tk()
fenster.title("Vokabel Trainer")
fenster.geometry("500x400")


def start():

    def platzhalter():
        tk.Label(fenster, text="").pack()

    def menu():

        def vokabel_hinzufuegen():
            for widget in fenster.winfo_children():
                widget.destroy()

            tk.Label(fenster, text="=" * 40).pack()
            tk.Label(fenster, text="➕ NEUE VOKABEL HINZUFÜGEN").pack()
            tk.Label(fenster, text="=" * 40).pack()

            tk.Label(fenster, text="Deutsch:").pack()
            deutsch_entry = tk.Entry(fenster)
            deutsch_entry.pack()

            tk.Label(fenster, text="Englisch:").pack()
            englisch_entry = tk.Entry(fenster)
            englisch_entry.pack()

            meldung = tk.Label(fenster, text="")
            meldung.pack()

            def speichern():
                schluessel = deutsch_entry.get().strip().lower()
                wert = englisch_entry.get().strip().lower()

                if not schluessel:
                    meldung.config(text="⚠ Bitte ein deutsches Wort eingeben.")
                    return

                if any(char.isdigit() for char in schluessel):
                    meldung.config(text="⚠ Zahlen sind nicht erlaubt.")
                    return

                if not wert:
                    meldung.config(text="⚠ Bitte ein englisches Wort eingeben.")
                    return

                if any(char.isdigit() for char in wert):
                    meldung.config(text="⚠ Zahlen sind nicht erlaubt.")
                    return

                if schluessel in woerterbuch and woerterbuch[schluessel] == wert:
                    meldung.config(text="⚠ Diese Vokabel existiert bereits.")
                    return

                woerterbuch[schluessel] = wert

                cursor.execute(
                    "INSERT INTO vokabeltrainer (deutsch, englisch) VALUES (?, ?)",
                    (schluessel, wert)
                )

                conn.commit()

                meldung.config(text="✅ Vokabel erfolgreich hinzugefügt.")

                deutsch_entry.delete(0, tk.END)
                englisch_entry.delete(0, tk.END)

            tk.Button(
                fenster,
                text="Vokabel speichern",
                command=speichern
            ).pack(pady=10)

            tk.Button(
                fenster,
                text="Zurück zum Menü",
                command=menu
            ).pack()

        def vokabel_trainieren():

            for widget in fenster.winfo_children():
                widget.destroy()

            tk.Label(fenster, text="=" * 40).pack()
            tk.Label(fenster, text="🎯 VOKABELTRAINING").pack()
            tk.Label(fenster, text="=" * 40).pack()

            vokabeltrainieren_woerterbuch = woerterbuch.copy()

            frage = tk.Label(fenster, text="")
            frage.pack()

            antwort_entry = tk.Entry(fenster)
            antwort_entry.pack()

            meldung = tk.Label(fenster, text="")
            meldung.pack()

            aktuelles_wort = {"wert": ""}

            def neues_wort():

                if not vokabeltrainieren_woerterbuch:
                    frage.config(
                        text="🎉 Alle Vokabeln wurden richtig beantwortet!"
                    )

                    pruefen_button.config(state="disabled")
                    naechstes_button.config(state="disabled")
                    return

                wort = random.choice(
                    list(vokabeltrainieren_woerterbuch.keys())
                )

                aktuelles_wort["wert"] = wort

                frage.config(
                    text=f"Übersetze '{wort}':"
                )

                antwort_entry.delete(0, tk.END)
                meldung.config(text="")

            def pruefen():
                global zaehler
                global woerter

                antwort = antwort_entry.get().strip().lower()

                if not antwort:
                    meldung.config(
                        text="⚠ Bitte eine Antwort eingeben."
                    )
                    return

                wort = aktuelles_wort["wert"]

                if antwort == woerterbuch[wort].lower():

                    meldung.config(
                        text="✅ Richtig!"
                    )

                    zaehler += 1

                    del vokabeltrainieren_woerterbuch[wort]

                else:

                    meldung.config(
                        text=f"❌ Falsch! Richtige Lösung: {woerterbuch[wort]}"
                    )

                woerter += 1

            pruefen_button = tk.Button(
                fenster,
                text="Überprüfen",
                command=pruefen
            )
            pruefen_button.pack(pady=5)

            naechstes_button = tk.Button(
                fenster,
                text="Nächstes Wort",
                command=neues_wort
            )
            naechstes_button.pack(pady=5)

            tk.Button(
                fenster,
                text="Zurück zum Menü",
                command=menu
            ).pack(pady=5)

            neues_wort()

        def woerterbuch_anzeigen():
            print("Wörterbuch anzeigen")

        def statistik_anzeigen():
            print("Statistik anzeigen")

        def vokabel_loeschen():
            print("Vokabel löschen")

        def programm_schliessen():
            conn.close()
            fenster.destroy()

        for widget in fenster.winfo_children():
            widget.destroy()

        platzhalter()

        tk.Label(fenster, text=f"👋 Hallo {benutzername}").pack()
        tk.Label(fenster, text="Vokabeltrainer").pack()
        tk.Label(fenster, text="=" * 40).pack()

        tk.Label(fenster, text="1. Vokabel hinzufügen").pack()
        tk.Label(fenster, text="2. Vokabel trainieren").pack()
        tk.Label(fenster, text="3. Wörterbuch anzeigen").pack()
        tk.Label(fenster, text="4. Statistik anzeigen").pack()
        tk.Label(fenster, text="5. Vokabel löschen").pack()
        tk.Label(fenster, text="6. Programm schließen").pack()

        tk.Label(fenster, text="=" * 40).pack()

        tk.Label(fenster, text="Was willst du machen?").pack()

        menutext = tk.Entry(fenster)
        menutext.pack()

        fehlermeldung = tk.Label(fenster, text="")
        fehlermeldung.pack()

        def auswahl_pruefen():
            try:
                ergebnis = int(menutext.get())

                fehlermeldung.config(text="")

                if ergebnis == 1:
                    vokabel_hinzufuegen()

                elif ergebnis == 2:
                    vokabel_trainieren()

                elif ergebnis == 3:
                    woerterbuch_anzeigen()

                elif ergebnis == 4:
                    statistik_anzeigen()

                elif ergebnis == 5:
                    vokabel_loeschen()

                elif ergebnis == 6:
                    programm_schliessen()

                else:
                    fehlermeldung.config(
                        text="⚠ Bitte eine Zahl zwischen 1 und 6 eingeben."
                    )

            except ValueError:
                fehlermeldung.config(
                    text="⚠ Bitte nur Zahlen eingeben."
                )

        tk.Button(
            fenster,
            text="AUSWAHL BESTÄTIGEN",
            command=auswahl_pruefen
        ).pack()

    def starte_menu():
        global benutzername

        benutzername = eingabe.get().strip()

        if not benutzername:
            benutzername = "Benutzer"

        menu()

    platzhalter()

    tk.Label(
        fenster,
        text="!Willkommen bei dem Vokabeltrainer!"
    ).pack()

    tk.Label(
        fenster,
        text="Wie ist dein Name:"
    ).pack()

    platzhalter()

    eingabe = tk.Entry(fenster)
    eingabe.pack()

    tk.Button(
        fenster,
        text="ABGABE",
        command=starte_menu
    ).pack()


start()
fenster.mainloop()