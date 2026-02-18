from Persistencia.Entidades.Entidade import Entidade
from datetime import datetime

class Log(Entidade):
    def __init__(self, id, acao, tabela_afetada, id_registro, id_usuario, data_hora=None, detalhes=None):
        super().__init__(id)
        self.__acao = acao
        self.__tabela_afetada = tabela_afetada
        self.__id_registro = id_registro
        self.__id_usuario = id_usuario
        self.__data_hora = data_hora or datetime.now().isoformat()
        self.__detalhes = detalhes
    
    # Métodos GET
    def getAcao(self):
        return self.__acao
    
    def getTabelaAfetada(self):
        return self.__tabela_afetada
    
    def getIdRegistro(self):
        return self.__id_registro
    
    def getIdUsuario(self):
        return self.__id_usuario
    
    def getDataHora(self):
        return self.__data_hora
    
    def getDetalhes(self):
        return self.__detalhes
    
    # Métodos SET
    def setAcao(self, acao):
        self.__acao = acao
    
    def setTabelaAfetada(self, tabela_afetada):
        self.__tabela_afetada = tabela_afetada
    
    def setIdRegistro(self, id_registro):
        self.__id_registro = id_registro
    
    def setIdUsuario(self, id_usuario):
        self.__id_usuario = id_usuario
    
    def setDataHora(self, data_hora):
        self.__data_hora = data_hora
    
    def setDetalhes(self, detalhes):
        self.__detalhes = detalhes