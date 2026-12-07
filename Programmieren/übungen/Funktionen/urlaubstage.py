def urlaub():
    urlaubstage = 0
    alter = int(input("Wie alt bist du: "))
    gdb = int(input("Wie ist dein Grad der Behingderung: "))
    bzg = int(input("Wie lange arbeitest du für den Betrieb: "))

    if alter < 18:
        urlaubstage = 30
    elif alter <= 55:
        urlaubstage = 26
    else:
        urlaubstage = 28

    if gdb >= 50:
        urlaubstage += 5

    if bzg > 10:
        urlaubstage += 2

    return urlaubstage

def main():
    tage = urlaub()
    print(f"Du hast {tage} Urlaubstage zur Verfügung")

#main()

def fuese():
    while True:
        eingabe = int(input("anmachen(1) / ausmachen(0): "))
        print(f"Eingabe: {eingabe}")

        if eingabe == 0:
            break
    print("Schleife wurde beendet")

fuese()