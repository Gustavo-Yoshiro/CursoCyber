class Forma:
    def __init__(self,lados):
        self.lados = lados
    
    def area(self):
        pass


class Circulo(Forma):
    def __init__(self, lados, raio):
        super().__init__(lados)
        self.raio = raio
    
    def area(self):
        area = 3.14 * (self.raio ** 2)
        return area
    

class Quadrado(Forma):
    def __init__(self, lados,valor_lados):
        super().__init__(lados)
        self.valor_lados = valor_lados
    
    def area(self):
        area = self.valor_lados ** 2
        return area


circulo1 = Circulo(0,4)
print(circulo1.area())

quadrado1 = Quadrado(4,3)
print(quadrado1.area())