
from RpgTurnos.Service.InimigoService import InimigoService

class InimigoServiceImpl(InimigoService):
    def calcular_xp_ganho(self, inimigo, jogador):
    
        base_xp = inimigo["nivel"] * 10
        xp = base_xp * inimigo["fase"] - jogador["nivel"]
        return xp if xp > 0 else 0