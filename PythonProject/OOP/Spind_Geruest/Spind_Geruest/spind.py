class Spind:
    def __init__(self, nummer: int):
        self.__nummer = nummer
        self.__mieter = None         # 0..1 -> None bedeutet: frei

    def get_nummer(self) -> int:
        return self.__nummer

    def get_mieter(self):
        return self.__mieter

    def set_mieter(self, schueler) -> None:
        self.__mieter = schueler

    def ist_frei(self) -> bool:
        return self.__mieter is None

    ''' Wenn der Spind frei ist, soll die Nummer des Spinds zurückgegeben werden
    Sonst soll die Nummer, der Mieter und die Klasse zurückgegeben werden '''

    def get_info(self) -> str:
        if self.ist_frei():
            return f"Spind: {self.__nummer} ist frei"

        return f"Spindnummer: {self.__nummer}, {self.__mieter.get_name()}[{self.__mieter.get_klasse()}]"

