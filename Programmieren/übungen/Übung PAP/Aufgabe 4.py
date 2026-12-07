name = input("Wie latutet dein Vor- und Nachname? ")
einkommen = float(input("Wie ist dein Einkommen(in Dublonen)"))
if einkommen < 10000:
    steuer = einkommen * 0.4
elif 10000 < einkommen < 30000:
    steuer = einkommen * 0.55
elif 30000 < einkommen < 70000:
    steuer = einkommen * 0.75
else:
    steuer = einkommen * 0.82
print(f"Der Steuerzahler {name}, muss für das laufende Jahr {steuer} Dublonen dem Steueramt bezahlen!")


