class Schueler:
    def __init__(self, name: str, klasse: str):
        self.__name = name
        self.__klasse = klasse
        self.__spind = None          # 0..1 -> None bedeutet: kein Spind

    def get_name(self) -> str:
        return self.__name

    def get_klasse(self) -> str:
        return self.__klasse

    def get_spind(self):
        return self.__spind

    def set_spind(self, spind) -> None:
        self.__spind = spind
