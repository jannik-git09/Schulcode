zugehoerigkeit = int(input("Wie viele Jahre arbeitest du bereits? "))
umsatz = int(input("Wie ist dein Monatsumsatz? "))
if zugehoerigkeit < 5:
    gehalt = 1700
elif zugehoerigkeit > 10:
    gehalt = 2100
else:
    gehalt = 2700

if umsatz < 5000:
    zuschlag = umsatz * 0.1
elif umsatz > 10000:
    zuschlag = umsatz * 0.15
else:
    zuschlag = umsatz * 0.23

brutto = gehalt + zuschlag
print(f"Das Bruttogehalt beträgt {brutto} Euro!")

