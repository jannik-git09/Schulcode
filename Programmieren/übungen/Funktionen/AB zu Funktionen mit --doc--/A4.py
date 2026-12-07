import random

def notenvergabe(note, augenfarbe, frisur, wetter):
    """
    Funktion soll anhand der Parameter die Abschlussnote berrechenen

    :param note: note 1-6
    :param augenfarbe: hell oder dunkel
    :param frisur: lange oder kurze haare
    :param wetter: schönes oder schlechtes wetter
    :type: int

    :return: abschlussnote
    :rtype: float
    """
    abschlussnote = round(note * 2) / 2
    if augenfarbe == 1:
        if frisur == 1:
            abschlussnote = note + (note * 0.1)
        elif frisur == 0:
            abschlussnote = note - (note * 0.1)
    elif augenfarbe == 0:
        if frisur == 1:
            abschlussnote = note - (note * 0.1)
        elif frisur == 0:
            abschlussnote = note + (note * 0.1)
    if wetter == 1:
        abschlussnote -= 1
    print(f"Deine Abschlussnote beträgt {round(abschlussnote * 2) / 2}, aufgrund deiner Prüfungnote und den angegebenen Informationen.")
    print("---------------")
    return abschlussnote

def zufallnotenvergabe():
    """
    Funktion soll anhand der von Zufall generierten Daten, die Abschlussnote bestimmen

    :param: note: note 1-6
    :param: augenfarbe: hell oder dunkel
    :param: frisur: lange oder kurze haare
    :param: wetter: schön oder schlecht
    :type: int

    :return: abschlussnote
    :rtype: float
    """
    abschlussnote = round(note * 2) /2
    if augenfarbe == 1:
        if frisur == 1:
            abschlussnote = note + (note * 0.1)
        elif frisur == 0:
            abschlussnote = note - (note * 0.1)
    elif augenfarbe == 0:
        if frisur == 1:
            abschlussnote = note - (note * 0.1)
        elif frisur == 0:
            abschlussnote = note + (note * 0.1)
    if wetter == 1:
        abschlussnote -= 1

    print(f"Deine Abschlussnote durch Zufall beträgt {round(abschlussnote * 2) / 2}, aufgrund der vom Zufallsgenerator ausgewählten Daten.")
    print("---------------")
    return abschlussnote



rechnen = True
auswahl = int(input("Möchtest du deine Noten anhand der von dir gegebenen Daten (1) oder anhand der vom zufall generierten Daten (2) berrechen lassen?"))
print("---------------")

while rechnen:
    if auswahl == 1:
        note = float(input("Welche Note von 1-6 hat der Schüler: "))
        augenfarbe = int(input("Welche Augenfarbe hat der Schüler (dunkel = 1 und hell = 0): "))
        frisur = int(input("Was hat der Schüler für Haare (kurze = 1 und lange = 0): "))
        wetter = int(input("Wie ist das Wetter (schön = 1 und schlecht = 0): "))
        print("---------------")
        notenvergabe(note, augenfarbe, frisur, wetter)
        rechnen = False
    elif auswahl == 2:
        note = random.randint(1, 6)
        print(f"note: {note}")
        augenfarbe = random.randint(0, 1)
        print(f"augenfarbe: {augenfarbe}")
        frisur = random.randint(0, 1)
        print(f"frisur: {frisur}")
        wetter = random.randint(0, 1)
        print(f"wetter: {wetter}")
        print("---------------")
        zufallnotenvergabe()
        rechnen = False
    else:
        print("ungültige Antwort!")
        auswahl = int(input("Möchtest du deine Noten anhand der von dir gegebenen Daten (1) oder anhand der vom zufall generierten Daten (2) berrechen lassen?"))
        print("---------------")


