from Entidades.Entidade import Entidade
from datetime import datetime

class Atendimento(Entidade):
    def __init__(self, id, data, hora, descricao, id_pet, id_veterinario=None, id_atendente=None, diagnostico=None, data_registro=None):
        super().__init__(id)
        self.__data = data
        self.__hora = hora
        self.__descricao = descricao
        self.__diagnostico = diagnostico
        self.__id_pet = id_pet
        self.__id_veterinario = id_veterinario
        self.__id_atendente = id_atendente
        self.__data_registro = data_registro or datetime.now().isoformat()
    
    # Métodos GET
    def getData(self):
        return self.__data
    
    def getHora(self):
        return self.__hora
    
    def getDescricao(self):
        return self.__descricao
    
    def getDiagnostico(self):
        return self.__diagnostico
    
    def getIdPet(self):
        return self.__id_pet
    
    def getIdVeterinario(self):
        return self.__id_veterinario
    
    def getIdAtendente(self):
        return self.__id_atendente
    
    def getDataRegistro(self):
        return self.__data_registro
    
    # Métodos SET
    def setData(self, data):
        self.__data = data
    
    def setHora(self, hora):
        self.__hora = hora
    
    def setDescricao(self, descricao):
        self.__descricao = descricao
    
    def setDiagnostico(self, diagnostico):
        self.__diagnostico = diagnostico
    
    def setIdPet(self, id_pet):
        self.__id_pet = id_pet
    
    def setIdVeterinario(self, id_veterinario):
        self.__id_veterinario = id_veterinario
    
    def setIdAtendente(self, id_atendente):
        self.__id_atendente = id_atendente
    
    def setDataRegistro(self, data_registro):
        self.__data_registro = data_registro