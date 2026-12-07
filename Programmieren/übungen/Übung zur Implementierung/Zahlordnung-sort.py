zahl1 = float(input("Gib mir die 1. Zahl: "))
zahl2 = float(input("Gib mir eine 2. Zahl: "))
zahl3 = float(input("Gib mir eine letzte Zahl: "))

reihenfolge = []
reihenfolge.append(zahl1)
reihenfolge.append(zahl2)
reihenfolge.append(zahl3)
reihenfolge.sort()
print(f"{reihenfolge[0]} Ist die niedrigste Zahl")
print(f"{reihenfolge[2]} Ist die höchste Zahl")