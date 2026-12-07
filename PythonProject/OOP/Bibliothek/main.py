from Schueler import Schueler
from Buecher import Buch
from Bibliothek import Bibliothek

meineBibliothek = Bibliothek()

def menu():
    print("Welcome to Bibliothek")
    print("==========")
    print("1. Buch aufnehemen")
    print("2. Schüler aufnehmen")
    print("3. Buch ausleihen")
    print("4. Buch zurückgeben")
    print("5. Alle Bücher mit Ausleihstatus anzeigen")
    print("6. Ausgeliehene Bücher eines Schülers anzeigen")
    print("0. Beenden")
    print("==========")

def main():
    weiter = True
    while weiter:
        menu()
        auswahl = int(input("Was möchtest du machen: "))
        print("=========")

        try:
            if auswahl == 1:
                titel = input("Titel des Buches: ")
                autor = input("Autor des Buches: ")
                isbn = input("ISBN des Buches: ")

                neues_buch = Buch(titel, autor, isbn)
                erfolg = meineBibliothek.buchAufnehmen(neues_buch)

                if erfolg:
                    print("Buch wurde erfolgreich aufgenommen!")
                else:
                    print("Ein Buch mit dieser ISBN existiert bereits.")
                input()

            elif auswahl == 2:
                name = input("Name des Schülers: ")
                klassenstufe = int(input("Klassenstufe: "))
                schuelerID = int(input("SchülerID: "))

                neuer_schueler = Schueler(name, klassenstufe, schuelerID)
                erfolg = meineBibliothek.schuelerAufnehmen(neuer_schueler)

                if erfolg:
                    print("Schüler wurde erfolgreich aufgenommen!")
                else:
                    print("Ein Schüler mit dieser ID existiert bereits.")
                input()

            elif auswahl == 3:
                schuelerID = int(input("Die SchülerID des ausleihenden: "))
                isbn = input("ISBN des ausleihenden Buches: ")

                erfolg = meineBibliothek.buch_ausleihen(schuelerID, isbn)
                if erfolg:
                    print("Buch wurde erfolgreich ausgeliehen!")
                else:
                    print("Das Ausleihen ist fehlgeschlagen! Grund: Schüler oder Buch wurde nicht gefunden!")
                input()

            elif auswahl == 4:
                isbn = input("ISBN des zurückgebenden Buches: ")

                erfolg = meineBibliothek.buch_zurueckgeben(isbn)
                if erfolg:
                    print("Buch wurde erfolgreich zurückgegeben!")
                else:
                    print("Rückgabe fehlgeschlagen! Grund: Buch wurde nicht gefunden oder war gar nicht ausgeliehen!")
                input()

            elif auswahl == 5:
                buecher_liste = (meineBibliothek.get_buecher())
                if len(buecher_liste) != 0:
                    print("Bücher der Biblithek: ")
                    print(meineBibliothek.buecherAnzeigen(buecher_liste))
                else:
                    print("Die Bibliothek besitzt derzeit keine Bücher")
                input()

            elif auswahl == 6:
                name = input("Name vom Schüler: ")
                schuelerID = int(input("Schüler-ID: "))
                ausgeliehen = meineBibliothek.ausgelieheneBuecher(schuelerID)

                if ausgeliehen is None:
                    print("Schüler wurde nicht gefunden!")
                elif len(ausgeliehen) == 0:
                    print("Der Schüler hat keine Bücher ausgeliehen!")
                else:
                    print(f"Ausgeliehene Bücher von {name}: ")
                    print(meineBibliothek.buecherAnzeigen(ausgeliehen))
                input()

            elif auswahl == 0:
                print("Programm wird beendet!")
                weiter = False

            else:
                print("Bitte gib eine Zahl von 0 bis 6 ein!")


        except ValueError:
            print("Bitte gib eine gültige Zahl ein!")
main()