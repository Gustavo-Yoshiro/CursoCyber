from RpgTurnos.Persistencia.Entidade.Personagem import Personagem

class Jogador(Personagem):
    def __init__(self, x, y, nome, classe, nivel, vida, ataque, defesa, experiencia, pontos_atributo,forca, inteligencia,agilidade, ouro):
        super().__init__(nome, nivel, vida, ataque, defesa,forca,inteligencia,agilidade)
        self.__x = x
        self.__y = y
        self.__classe = classe
        self.__experiencia = experiencia
        self.__pontos_atributo = pontos_atributo
        self.__ouro = ouro
        self.__fase = 1  

    def getX(self):
        return self.__x
    
    def getY(self):
        return self.__y
    
    def getClasse(self):
        return self.__classe
    
    def getOuro(self):
        return self.__ouro
    
    def getFase(self):
        return self.__fase
    def getExperiencia(self):
        return self.__experiencia
    
    def getPontosAtributo(self):
        return self.__pontos_atributo

    # Métodos SET
    def setExperiencia(self, experiencia):
        self.__experiencia = experiencia

    def setPontosAtributo(self, pontos_atributo):
        self.__pontos_atributo = pontos_atributo
    def setX(self, x):
        self.__x = x

    def setY(self, y):
        self.__y = y

    def setClasse(self, classe):
        self.__classe = classe

    def setOuro(self, ouro):
        self.__ouro = ouro

    def setFase(self, fase):
        self.__fase = fase