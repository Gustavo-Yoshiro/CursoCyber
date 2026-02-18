from abc import ABC, abstractmethod

class PersonagemService(ABC):

    @abstractmethod
    def atacar(self, atacante, alvo): pass

    @abstractmethod
    def receber_dano(self, personagem, dano): pass

