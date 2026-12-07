weiter = "ja"
while weiter == "ja":
    schaltung = input("Welche Rechnung soll ich durchführen? (R1/R2): ")
    zahl1 = float(input("Gib mir den 1. Wiederstand: "))
    zahl2 = float(input("Gib mir den 2. Wiederstand: "))
    if schaltung == "R1":
        rges = zahl1 + zahl2
        print(f"Der Wiederstand der Reihenschaltung beträgt {rges}!")
    elif schaltung == "R2":
        rges = (zahl1 * zahl2) / (zahl1 + zahl2)
        print(f"Der Wiederstand für die Parallelschaltung beträgt {rges}!")
    weiter = input("Soll ich einen weiteren Wiederstand berrechen (ja/nein)")
