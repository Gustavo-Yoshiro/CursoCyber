class Carro:
    def __init__(self,marca, modelo,ligado):
        self.marca = marca 
        self.modelo = modelo
        self.ligado = ligado

    def descricao(self):
        return f"{self.marca} {self.modelo}"

    def ligar(self):
        self.ligado = True
        return ("Carro ligado")
    
    def desligar(self):
        self.ligado = False
        return ("Carro desligado")


carro1 = Carro("Toyota","Etios",False) #instanciando objeto
print(carro1.descricao())
print(carro1.desligar())
print(carro1.ligar())