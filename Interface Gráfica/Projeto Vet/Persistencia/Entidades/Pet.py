from Persistencia.Entidades.Entidade import Entidade

class Pet(Entidade):
    def __init__(self, id, nome, raca, especie, idade, id_tutor, foto_path=None):
        super().__init__(id)
        self.__nome = nome
        self.__raca = raca
        self.__especie = especie
        self.__idade = idade
        self.__id_tutor = id_tutor
        self.__foto_path = foto_path
    
    # Métodos GET
    def getNome(self):
        return self.__nome
    
    def getRaca(self):
        return self.__raca
    
    def getEspecie(self):
        return self.__especie
    
    def getIdade(self):
        return self.__idade
    
    def getIdTutor(self):
        return self.__id_tutor
    
    def getFotoPath(self):
        return self.__foto_path
    
    # Métodos SET
    def setNome(self, nome):
        self.__nome = nome
    
    def setRaca(self, raca):
        self.__raca = raca
    
    def setEspecie(self, especie):
        self.__especie = especie
    
    def setIdade(self, idade):
        self.__idade = idade
    
    def setIdTutor(self, id_tutor):
        self.__id_tutor = id_tutor
    
    def setFotoPath(self, foto_path):
        self.__foto_path = foto_path