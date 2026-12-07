from _ast import While

K = float(1000.00)
while K > 0:
    b = input("Willst du Geld Einzahlen(E), Geld Abheben(A) oder nichts(N)?")
    if b == "E":
        M = float(input("Wie viel Geld willst du Einzahlen?"))
        K += M
        print(K)
    elif b == "A":
        a = float(input("Wie viel Geld willst du Abheben?"))
        K -= a
        print(K)
    elif b == "N":
        break
