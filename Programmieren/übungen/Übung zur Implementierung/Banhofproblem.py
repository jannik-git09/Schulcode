weiche1 = int(input("Wie ist die 1. Weiche gestellt(1/0) "))
if weiche1 == 1:
    weiche2= int(input("Wie ist die 2.Weiche gestellt(1/0) "))
    if weiche2 == 1:
        print("Der Zug fährt in Bahnhof 1 ein!")
    else:
        weiche3 = int(input("Wie ist die 3. Weiche gestellt(1/0) "))
        if weiche3 == 1:
            print("Der Zug fährt in Banhof 1 ein" )
        else:
            print("Der Zug fährt in Banhof 0 ein")
else:
    weiche3 = int(input("Wie ist die 3. Weiche gestellt(1/0) "))
    if weiche3 == 1:
        print("Der Zug fährt in Banhof 1 ein")
    else:
        print("Der Zug fährt in Banhof 0 ein")



