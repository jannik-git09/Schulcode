alter = int(input("Wie alt bist du?"))
if alter <= 12:
    print("Du bist noch ein Kind")
elif alter <= 19:
    print("Du bist ein Teenager")
elif alter <= 64:
    print("Du bist ein Erwachsener")
else:
    print("Du bist ein Senior")