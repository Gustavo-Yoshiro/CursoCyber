from RpgTurnos.Persistencia.Entidade.Personagem import Personagem

class Inimigo(Personagem):
    def __init__(self, nome,tipo, nivel, vida, ataque, defesa,forca, inteligencia,agilidade,fase):
        super().__init__(nome, nivel, vida, ataque, defesa,forca,inteligencia,agilidade)
        self.__tipo = tipo
        self.__fase = fase
        self.setVida(self.getVida() + int(self.getVida() * 0.1 * fase))
        self.setAtaque(self.getAtaque() + int(self.getAtaque() * 0.05 * fase))
        self.setDefesa(self.getDefesa() + int(self.getDefesa() * 0.05 * fase))

    def getTipo(self):
        return self.__tipo
    
    def getFase(self):
        return self.__fase

    def set_tipo(self, tipo):
        self.__tipo = tipo

    def set_fase(self, fase):
        self.__fase = fase
