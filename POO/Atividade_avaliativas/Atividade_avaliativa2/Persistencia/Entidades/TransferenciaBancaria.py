from Entidades.Pagamentos import Pagamento

class TransferenciaBancaria(Pagamento):
    def __init__(self, valor, data_hora, status,codigo_banco, conta_origem, conta_destino):
        super().__init__(valor, data_hora, status)
        self.__codigo_banco = codigo_banco
        self.__conta_origem = conta_origem
        self.__conta_destino = conta_destino

    def getCodigoBanco(self):
        return self.__codigo_banco
    
    def setCodigoBanco(self, codigo_banco):
        self.__codigo_banco = codigo_banco

    def getContaOrigem(self):
        return self.__conta_origem
    
    def setContaOrigem(self, conta_origem):
        self.__conta_origem = conta_origem
    
    def getContaDestino(self):
        return self.__conta_destino
    
    def setContaDestino(self, conta_destino):
        self.__conta_destino = conta_destino

