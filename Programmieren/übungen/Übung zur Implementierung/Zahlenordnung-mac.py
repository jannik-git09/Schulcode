zahl1 = float(input("Gib mir die 1. Zahl: "))
zahl2 = float(input("Gib mir eine 2. Zahl: "))
zahl3 = float(input("Gib mir eine letzte Zahl: "))

reihenfolge = []
reihenfolge.append(zahl1)
reihenfolge.append(zahl2)
reihenfolge.append(zahl3)
maximum = max(reihenfolge)
minimum = min(reihenfolge)
print(f"{minimum} Ist die niedrigste Zahl")
print(f"{maximum} Ist die höchste Zahl")