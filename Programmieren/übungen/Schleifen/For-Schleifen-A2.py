import math
grenze = int(input("Grenze: "))

def istPrim(n):
    wurzel = int(math.sqrt(n))
    for i in range(2, wurzel +1):
        if n % i == 0:
            return False
    return True

for n in range(2, grenze +1):
    erg = istPrim(n)
    if erg == True:
        print(n)















