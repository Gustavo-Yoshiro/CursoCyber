class Eletronico:
    def __init__(self, ligado = False):
        self.ligado = ligado

    
class ReprodutorMidia:
    def __init__(self):
        pass

    def play(self):
        self.ligado = True



class Smartphone(Eletronico,ReprodutorMidia):
    pass

celula = Smartphone()
print(celula.ligado)

celula.play()
print(celula.ligado)