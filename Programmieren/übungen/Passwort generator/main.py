import string
import secrets

def passwortgenerator():
    print("Wilkommen bei dem Passwort generierer!")
    laenge = int(input("Wie lang soll das Passwort sein: "))
    print("---------------")
    neues = laenge
    sicher = False
    password = ""

    while sicher == False:
        while laenge < 8:
            print("Ungültige Laenge")
            laenge = int(input("Wie lang soll das Passwort sein: "))
            print("---------------")
            neues = laenge
        while laenge != 0:
            zeichen = string.ascii_letters + string.digits + string.punctuation
            password += secrets.choice(zeichen)
            laenge -= 1
        if (
            any(c in string.ascii_lowercase for c in password) and
            any(c in string.ascii_uppercase for c in password) and
            any(c in string.digits for c in password) and
            any(c in string.punctuation for c in password)):
            sicher = True
            print(f"Das ist dein neues Passwort: {password}")
            print("---------------")
            return password
        else:
            print(f"Dies ist das Generierte Passwort: {password}")
            anders = input("Das generierte Passwort ist allerdings nicht sicher genug! Soll ich ein neues generieren: ")
            print("---------------")
            if anders == "ja":
                password = ""
                laenge = neues
            else:
                print(f"Dein Passwort bleibt {password} ")
                print("---------------")
                return password
passwortgenerator()


