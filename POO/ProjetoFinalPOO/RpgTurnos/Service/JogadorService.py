from abc import ABC, abstractmethod

class JogadorService(ABC):
    
    @abstractmethod
    def usar_habilidade_especial(self, jogador): pass

    @abstractmethod
    def comprar_item(self, jogador, preco): pass

    @abstractmethod
    def avancar_fase(self, jogador): pass

    @abstractmethod
    def ganhar_experiencia(self, personagem, xp): pass

    @abstractmethod
    def aumentar_atributo(self, personagem, atributo, quantidade): pass