class Pagamento:
    def __init__(self, valor, data_hora, status, metodo_tipo, metodo_id):
        self.__valor = valor
        self.__data_hora = data_hora
        self.__status = status
        self.__metodo_tipo = metodo_tipo
        self.__metodo_id = metodo_id

    def getValor(self):
        return self.__valor
    
    def setValor(self, valor):
        self.__valor = valor

    def getDataHora(self):
        return self.__data_hora
    
    def setDataHora(self, data_hora):
        self.__data_hora = data_hora
    
    def getStatus(self):
        return self.__status
    
    def setStatus(self, status):
        self.__status = status

    def getMetodTipo(self):
        return self.__metodo_tipo

    def setMetodoTipo(self, metodo_tipo):
        self.__metodo_tipo = metodo_tipo

    def getMetodoId(self):
        return self.__metodo_id

    def setMetodoId(self, metodo_id):
        self.__metodo_id = metodo_id