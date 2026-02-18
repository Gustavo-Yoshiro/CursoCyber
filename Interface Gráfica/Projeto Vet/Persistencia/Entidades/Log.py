from Persistencia.Entidades.Entidade import Entidade
from datetime import datetime

class Log(Entidade):
    def __init__(self, id, acao, tabela_afetada, id_registro, usuario_id, data_hora=None, detalhes=None):
        super().__init__(id)
        self.__acao = acao
        self.__tabela_afetada = tabela_afetada
        self.__id_registro = id_registro
        self.__usuario_id = usuario_id
        self.__data_hora = data_hora or datetime.now()
        self.__detalhes = detalhes

    # Getters
    @property
    def acao(self):
        return self.__acao
    
    @property
    def tabela_afetada(self):
        return self.__tabela_afetada
    
    @property
    def id_registro(self):
        return self.__id_registro
    
    @property
    def usuario_id(self):
        return self.__usuario_id
    
    @property
    def data_hora(self):
        return self.__data_hora
    
    @property
    def detalhes(self):
        return self.__detalhes

    # Setters
    @acao.setter
    def acao(self, value):
        self.__acao = value
        
    @tabela_afetada.setter
    def tabela_afetada(self, value):
        self.__tabela_afetada = value
        
    @id_registro.setter
    def id_registro(self, value):
        self.__id_registro = value
        
    @usuario_id.setter
    def usuario_id(self, value):
        self.__usuario_id = value
        
    @data_hora.setter
    def data_hora(self, value):
        self.__data_hora = value
        
    @detalhes.setter
    def detalhes(self, value):
        self.__detalhes = value