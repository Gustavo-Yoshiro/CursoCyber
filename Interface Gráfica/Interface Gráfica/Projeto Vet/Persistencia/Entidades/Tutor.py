from Entidades.Pessoas import Pessoa

class Tutor(Pessoa):
    def __init__(self, id, nome, telefone, email, cpf, data_cadastro):
        super().__init__(id, nome, telefone, email)
        self.__cpf = cpf
        self.__data_cadastro = data_cadastro
    
    # Métodos GET
    def getCpf(self):
        return self.__cpf
    
    def getDataCadastro(self):
        return self.__data_cadastro
    
    # Métodos SET
    def setCpf(self, cpf):
        self.__cpf = cpf
    
    def setDataCadastro(self, data_cadastro):
        self.__data_cadastro = data_cadastro