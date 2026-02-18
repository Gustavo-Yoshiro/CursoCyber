class Pessoa:
    def __init__(self,nome, idade):
        self.nome = nome
        self.idade = idade
    
    def apresentar(self):
        return (f"Olá, sou {self.nome} e tenho {self.idade} anos!")
    
japa = Pessoa('Gustavo',19)

print(japa.apresentar())