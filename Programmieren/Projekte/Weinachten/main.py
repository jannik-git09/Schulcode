import secrets
import string

def generiere_sicheren_string(laenge):
    buchstaben_pool = string.ascii_letters + string.digits + string.punctuation # Fügt Ziffern und Sonderzeichen hinzu
    ergebnis = ''.join(secrets.choice(buchstaben_pool) for i in range(laenge))
    return ergebnis

# Beispiel: Generiert ein sicheres Passwort mit 10 Zeichen
sicheres_passwort = generiere_sicheren_string(10)
print(f"Sicheres Passwort: {sicheres_passwort}")