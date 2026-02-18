class Veiculo:
    def __init__(self,modelo, marca):
        self.modelo = modelo
        self.marca = marca




class Carro(Veiculo):
    def __init__(self, modelo, marca,buzina):
        super().__init__(modelo, marca)
        self.buzina = buzina

class Moto(Veiculo):
    def __init__(self, modelo, marca, buzina):
        super().__init__(modelo, marca)
        self.buzina = buzina
    

carrinho = Carro('foda', 'top','Bí Bí')
print(carrinho.buzina)

motinha = Moto('daora', 'top', 'Bé Bé')
print(motinha.buzina)