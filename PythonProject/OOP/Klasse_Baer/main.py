from OOP.Klasse_Baer.Baer import Baer

meinBaer = Baer("Ben")
alter = meinBaer.get_alter()
print(alter)

gizmo = Baer("gizmo", 99.0, 300.0)
alter = gizmo.get_alter()
print(alter)

meinBaer.set_alter(53)
alter = meinBaer.get_alter()
print("neues alter:", alter)


name = meinBaer.get_name()
print(name)

meinBaer.set_name("poop")
name = meinBaer.get_name()
print("neuer Name:", name)