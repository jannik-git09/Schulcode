m = float(input("Wie viel wiegst du: "))
g = input("Bist du ein (m)ann, eine (f)rau oder noch ein (k)ind: ")
p = 0.8
gesc = 0
nochmehrgetrunken = True
while nochmehrgetrunken:
    s = input("Was hast du getrunken wein, bier oder scotch: ")
    v = int(input(f"Was ist das Volumen des {s} (ml): "))

    if s == "wein":
        e = 0.12
    elif s == "bier":
        e = 0.05
    elif s == "scotch":
        e = 0.46

    if g == "m":
        r = 0.7
    elif g == "f":
        r = 0.6
    elif g == "k":
        r = 0.8

    a = v * e * p
    c = a / (m * r)
    anderes = input("Hast du noch was anderes getrunken: ")
    if anderes == "ja":
        nochmehrgetrunken = True
        gesc += c
    elif anderes == "nein":
        nochmehrgetrunken = False
        gesc += c
print(f"Dein Blutalkoholgehalt beträgt {round(gesc, 2)} g/kg!")
