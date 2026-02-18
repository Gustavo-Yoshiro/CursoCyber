class Cachorro:
    def __init__(self,nome,raca):
        self.nome = nome
        self.raca = raca
    
    def latir(self):
        print("Au Au!")
    

cachorro = Cachorro("thor","shitzu")
cachorro.latir()
        