from schueler import Schueler
from spind import Spind

lisa = Schueler("Lisa Meyer", "FI-24A")
tom = Schueler("Tom Becker", "FI-24B")
spind1 = Spind(1)
spind2 = Spind(2)

# Beziehung auf BEIDEN Seiten setzen
lisa.set_spind(spind1)
spind1.set_mieter(lisa)

print(spind1.get_info())
print(spind2.get_info())
