zahl1 = int(input("Gib mir die erste Zahl:"))
zahl2 = int(input("Gib mir die zweite Zahl:"))
op = (input("Was möchtest du mit den Zahlen machen (A)ddieren/(S)ubtrahieren/(M)ultiplizieren or (D)ividieren?"))

if op == "A":
    op = zahl1 + zahl2
    print(op)
elif op == "S":
    op = zahl1 - zahl2
    print(op)
elif op == "M":
    op = zahl1 * zahl2
    print(op)
elif op == "D":
    op = zahl1 / zahl2
    print(op)