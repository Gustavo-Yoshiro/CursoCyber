class Entidade:
    def __init__(self, id):
        self.__id = id
    
    def getId(self):
        return self.__id
    
    def setId(self, id):
        self.__id = id