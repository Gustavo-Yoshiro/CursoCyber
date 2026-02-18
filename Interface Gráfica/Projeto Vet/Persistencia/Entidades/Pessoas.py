from Persistencia.Entidades.Entidade import Entidade

class Pessoa(Entidade):
    def __init__(self, id, nome,CPF, telefone, email):
        super().__init__(id)
        self.__nome = nome
        self.__CPF = CPF
        self.__telefone = telefone
        self.__email = email
    
    # Métodos GET
    def getNome(self):
        return self.__nome
    
    def getTelefone(self):
        return self.__telefone
    
    def getEmail(self):
        return self.__email
    
    def getCPF(self):
        return self.__CPF
    
    # Métodos SET
    def setNome(self, nome):
        self.__nome = nome
    
    def setTelefone(self, telefone):
        self.__telefone = telefone
    
    def setEmail(self, email):
        self.__email = email
    
    def setCPF(self,cpf):
        self.__CPF = cpf