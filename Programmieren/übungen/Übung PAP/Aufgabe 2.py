a = "ja"
geswert = 0
while a == "ja":
    alter = int(input("Wie alt ist die Antiquität? "))
    wert = int(input("Wie hoch ist der geschätzte Wert? "))
    if alter > 50:
        wwert = wert - (wert * 0.1)
    if alter > 25:
        wwert = wert - (wert * 0.1)
    else:
        wwert = wert - (wert * 0.3)
    einwert = input(f"Bist du mit {wwert} Euro zufrieden? ")
    if einwert == "ja":
        a = input("Hast du weitere Antiquitäten? ")
        geswert += wwert
        if a == "ja":
            continue
        elif a == "nein":
            print(f"Der gesamtpreis beträgt {geswert} Euro.")

    elif einwert == "nein":
        wwert = 0
        geswert += wwert
        a = input("Hast du weitere Antiquitäten? ")
        if a == "ja":
            continue
        elif a == "nein":
            print(f"Der gesamtpreis beträgt {geswert} Euro.")
