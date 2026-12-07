from eShuttle import EShuttle

print("=" * 40)
print("       WILLKOMMEN BEIM eSHUTTLE")
print("=" * 40)
print("Im Folgenden sollst du den Attributen des eShuttles die Werte zuordnen.\n")

id = input("Bitte geben Sie die ID (str): ")
standort = str(input("Bitte geben Sie den Standort (str) ein: "))
verbrauch = float(input("Bitte geben Sie den Verbrauch (float) des eShuttles ein: "))
akkukapzitaet = float(input("Bitte geben Sie die Akkukapazität (float) des eShuttles ein: "))
sitzplaetze = int(input("Bitte geben Sie die Anzahl der Sitzplätze (int) ein: "))
personenkapazitaet = int(input("Bitte geben Sie die maximale Personenkapazität (int) ein: "))

print("\nDas war es mit den Benutzereingaben! Viel Spaß mit deinem eigenen eShuttle :)")

meinShuttle = EShuttle(id, standort, verbrauch, akkukapzitaet, sitzplaetze, personenkapazitaet)

# ----- Reservierungen -----
print("\n" + "-" * 40)
print("RESERVIERUNGEN")
print("-" * 40)
anzahl_reservierungen = int(input("Wie viele Reservierungen willst du machen? "))
for i in range(anzahl_reservierungen):
    print(f"\nReservierung {i + 1}:")
    ticketnummer = int(input("  Ticketnummer: "))
    sitzplatznummer = int(input("  Gewünschte Sitzplatznummer: "))
    meinShuttle.reservieren(ticketnummer, sitzplatznummer)

# ----- Einsteigen -----
print("\n" + "-" * 40)
print("EINSTEIGEN")
print("-" * 40)
anzahl_einsteiger = int(input("Wie viele Personen wollen einsteigen? "))
for i in range(anzahl_einsteiger):
    ticketnummer = int(input(f"  Ticketnummer von Person {i + 1}: "))
    meinShuttle.einsteigen(ticketnummer)

# ----- Aussteigen -----
print("\n" + "-" * 40)
print("AUSSTEIGEN")
print("-" * 40)
anzahl_aussteiger = int(input("Wie viele Personen wollen aussteigen? "))
for i in range(anzahl_aussteiger):
    ticketnummer = int(input(f"  Ticketnummer von Person {i + 1}: "))
    meinShuttle.aussteigen(ticketnummer)

# ----- Fahren -----
print("\n" + "-" * 40)
print("FAHREN")
print("-" * 40)
strecke = float(input("Wie lang ist die Strecke (km)? "))
meinShuttle.fahren(strecke)

# ----- Aufladen -----
print("\n" + "-" * 40)
print("AUFLADEN")
print("-" * 40)
meinShuttle.aufladen()

# ----- Datenausgabe -----
print("\n" + "-" * 40)
print("DATENAUSGABE")
print("-" * 40)
meinShuttle.datenausgabe()