from Entidades.Pagamentos import Pagamento

class CartaoCredito(Pagamento):
    def __init__(self, valor, data_hora, status, numero, nome, data_validade, cvv):
        super().__init__(valor, data_hora, status)
        self.__numero = numero
        self.__nome = nome
        self.__data_validade = data_validade
        self.__cvv = cvv

    def getNumero(self):
        return self.__numero
    
    def setNumero(self,numero):
        self.__numero = numero

    def getNome(self):
        return self.__nome
    
    def setNome(self,nome):
        self.__nome = nome
    
    def getDataValidade(self):
        return self.__data_validade
    
    def setDataValidade(self, data_validade):
        self.__data_validade = data_validade

    def getCvv(self):
        return self.__cvv
    
    def setCvv(self,cvv):
        self.__cvv = cvv