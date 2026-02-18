from Entidades.Pagamentos import Pagamento

class PayPal(Pagamento):
    def __init__(self, valor, data_hora, status,email, senha):
        super().__init__(valor, data_hora, status)
        self.__email = email
        self.__senha = senha

    def getEmail(self):
        return self.__email
    
    def setEmail(self, email):
        self.__email = email

    def getSenha(self):
        return self.__senha
    
    def setSenha(self,senha):
        self.__senha = senha
        


