fussballspieler = {}
spieler = input("Wie heißt der Spieler: ")
fussballspieler[spieler] = {}
nation = input("Für welche Nation spielt er: ")
alter = int(input("Wie alt ist der Spieler: "))
fussballspieler[spieler]["Nation"] = nation
fussballspieler[spieler]["Alter"] = alter

print(fussballspieler)