liste = ["jannik", "Darion", "Sambambam", "Frau Bunse"]

print(liste)

for i in liste:
    print("Personen vom ATIW: ", i)

print()

for i in range(0, len(liste)):
    print("Personen vom ATIW: ", liste[i])

#liste bearbeiten
print()
liste[0] = "Max"
for i in range(0, len(liste)):
    print(liste[i])

#Eintrag hinzufügen
print()
liste.append("Herr Hoffmann")
liste.insert(3, "sam-ryan")

for i in range(0, len(liste)):
    print("Personen vom ATIW: ", liste[i])

#Eintrag löschen
print()
liste.remove("Max")
for i in range(0, len(liste)):
    print("Personen vom ATIW: ", liste[i])

liste.reverse()
print()
for i in range(0, len(liste)):
    print("Personen vom ATIW: ", liste[i])


