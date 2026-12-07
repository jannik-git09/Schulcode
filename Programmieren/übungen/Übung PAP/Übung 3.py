max = int(input("Was ist die maximale Füllmenge? "))
füllstand = 0
while füllstand + 10 < max:
    füllstand += 10
print(f"Der Wassertank ist jetzt mit {füllstand} Litern gefüllt.")


