class Baer:

    def __init__(self, name = "", alter = 12, gewicht = 0):
        self.__name = name
        self.__alter = alter
        self.__gewicht = gewicht
        self.__groesse = 200

    def get_alter(self):
        return self.__alter

    def set_alter(self, value):
        self.__alter = value

    def get_name(self):
        return self.__name

    def set_name(self, name):
        self.__name = name