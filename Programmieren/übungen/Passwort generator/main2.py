import string
import secrets

def passwortgenerator():
    """
        Die Funktion generiert ein Passwort

        Parameter:
        Keine

        Rückgabe:
        string: Passwort
        """
    print(passwortgenerator.__doc__)

    print("Wilkommen bei dem Passwort generierer!")
    laenge = int(input("Wie lang soll das Passwort sein: "))
    print("---------------")
    neues = laenge
    sicher = False
    password = ""

    while sicher == False:
        while laenge < 8:
            print("Ungültige Laenge, dass Passwort muss mindestens 8 Ziffern haben.")
            laenge = int(input("Wie lang soll das Passwort sein: "))
            print("---------------")
            neues = laenge

        sicherung = secrets.choice(string.ascii_uppercase) + secrets.choice(string.ascii_lowercase) + secrets.choice(string.digits) + secrets.choice(string.punctuation)
        for i in range(4):
            raus = secrets.choice(sicherung)
            password += raus
            sicherung = sicherung.replace(raus, "", 1)
            laenge -= 1

        while laenge != 0:
            zeichen = string.ascii_letters + string.digits + string.punctuation
            password += secrets.choice(zeichen)
            laenge -= 1

        print(f"Dies ist das Generierte Passwort: {password}")
        anders = input("Dies ist das generierte Passwort! Soll ich ein anderes generieren: ")
        print("---------------")
        if anders == "ja":
            password = ""
            laenge = neues
        elif anders == "nein":
            print(f"Dein Passwort bleibt {password} ")
            print("---------------")
            return password
        else:
            anders = input("ungültige Antwort ja/nein: ")

passwortgenerator()