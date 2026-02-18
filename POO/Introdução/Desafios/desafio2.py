import math
class Ponto:
    def __init__(self,x,y):
        self.x = x
        self.y = y
    
    def distancia(self):
        return math.sqrt((self.x[1] - self.x[0])**2 + (self.y[1] - self.y[0])**2)


pontos1 = Ponto([5,2],[7,5])
print(pontos1.distancia())