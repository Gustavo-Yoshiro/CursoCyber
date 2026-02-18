
class Usuario:
    
    def __init__(self,id, nome,cpf):
        self.__id = id
        self.__nome = nome
        self.__cpf = cpf
    

    def getId(self):
        return self.__id
    
    def setId(self,id):
        self.__id = id
    
    def getNome(self):
        return self.__nome
    
    def setNome(self, nome):
        self.__nome = nome

    def getCpf(self):
        return self.__cpf
    
    def stCpf(self, cpf):
        self.__cpf = cpf

