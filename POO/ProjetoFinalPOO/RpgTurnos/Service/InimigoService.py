from abc import ABC, abstractmethod

class InimigoService(ABC):
    
    @abstractmethod
    def calcular_xp_ganho(self, inimigo): pass

