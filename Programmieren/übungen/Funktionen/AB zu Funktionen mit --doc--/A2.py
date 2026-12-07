print("Wilkommen bei dem Rechteck berrechner")
laenge = float(input("Wie lang ist das Rechteck: "))
breite = float(input("Wie breit ist das Rechteck: "))

def flaeche(laenge, breite):
    """
    berrechnet den flaecheninhalt des Rechtecks

    :param laenge: laenge des Rechtecks
    :param breite: breite des Rechtecks

    :return: flaecheninhalt
    """
    flaecheninhalt = laenge * breite
    print(flaecheninhalt)
    return flaecheninhalt

def umfang(laenge, breite):
    """
    Funktion berrechnet den Umfang des Rechtecks

    :param laenge: laenge des Rechtecks
    :type: float

    :param breite: laenge des Rechtecks
    :type: float

    :return: umfang
    :rtype: float
    """
    umfang = (2*laenge) + (2*breite)
    print(umfang)
    return umfang

auswahl = input("Möchtest du den Umfang oder den Flaecheninhalt berrechnen?")
rechnen = True
while rechnen:
    if auswahl == "umfang":
        umfang(laenge,breite)
        rechnen = False
    elif auswahl == "flaecheninhalt":
        flaeche(laenge,breite)
        rechnen = False
    else:
        print("ungültige Eingabe")
        auswahl = input("Möchtest du den Umfang oder den Flaecheninhalt berrechnen?")