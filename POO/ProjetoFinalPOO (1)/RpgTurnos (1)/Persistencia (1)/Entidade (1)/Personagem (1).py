class Personagem:
    def __init__(self, nome, nivel, vida, ataque, defesa, forca, inteligencia, agilidade):
        self.__nome = nome
        self.__nivel = nivel
        self.__vida = vida
        self.__ataque = ataque
        self.__defesa = defesa

        self.__forca = forca
        self.__inteligencia = inteligencia
        self.__agilidade = agilidade

    def getNome(self):
        return self.__nome
    
    def getNivel(self):
        return self.__nivel
    
    def getVida(self):
        return self.__vida
    
    def getAtaque(self):
        return self.__ataque
    
    def getDefesa(self):
        return self.__defesa
    
    def getForca(self):
        return self.__forca
    
    def getInteligencia(self):
        return self.__inteligencia
    
    def getAgilidade(self):
        return self.__agilidade

    def setNome(self, nome):
        self.__nome = nome

    def setNivel(self, nivel):
        self.__nivel = nivel

    def setVida(self, vida):
        self.__vida = vida

    def setAtaque(self, ataque):
        self.__ataque = ataque

    def setDefesa(self, defesa):
        self.__defesa = defesa

    def setForca(self, forca):
        self.__forca = forca

    def setInteligencia(self, inteligencia):
        self.__inteligencia = inteligencia

    def setAgilidade(self, agilidade):
        self.__agilidade = agilidade