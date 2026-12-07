class Fahrgast:
    def __init__(self, name, ticket):
        self.__name = name
        self.__ticket = ticket

    def get_name(self):
        return self.__name
    def get_ticket(self):
        return self.__ticket

    def set_name(self, name):
        self.__name = name
    def set_ticket(self, ticket):
        self.__ticket = ticket