
from RpgTurnos.Service.InimigoService import InimigoService
import random

class InimigoServiceImpl(InimigoService):
    def calcular_xp_ganho(self, inimigo, jogador):
        
        nivel_diff = inimigo["nivel"] - jogador["nivel"]
        base_xp = inimigo["nivel"] * 10
        multiplicador_fase = 1 + (inimigo["fase"] * 0.1)
        
        if nivel_diff > 0: 
            bonus = nivel_diff * 2
        else:  
            bonus = max(nivel_diff, -5) 
            
        xp = (base_xp + bonus) * multiplicador_fase
        return max(round(xp), 1)  