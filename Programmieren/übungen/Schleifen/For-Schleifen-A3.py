groesse = int(input("Wie groß soll das Schachbrett sein: "))

def schachbrettmuster(groesse):
    for zeile in range(groesse):
        for spalte in range(groesse):
            if (zeile + spalte) % 2 == 0:
                print("#", end=" ")
            else:
                print(" ", end= " ")
        print()

schachbrettmuster(groesse)
