class Carro:
    def __init__(self, marca, modelo, velocidade_maxima):
        self.marca = marca  
        self.modelo = modelo  
        self.velocidade_maxima = velocidade_maxima  
        self.velocidade_atual = 0  
    
    def acelerar(self):
        if self.velocidade_atual < self.velocidade_maxima:
            self.velocidade_atual += 10
            print(f"{self.modelo} acelerando... Velocidade atual: {self.velocidade_atual} km/h")
        else:
            print(f"{self.modelo} já está na velocidade máxima!")

    def frear(self):
        if self.velocidade_atual > 0:
            self.velocidade_atual -= 10
            print(f"{self.modelo} freando... Velocidade atual: {self.velocidade_atual} km/h")
        else:
            print(f"{self.modelo} já está parado!")


class Pista:
    def __init__(self, nome, distancia, dificuldade):
        self.nome = nome  
        self.distancia = distancia  
        self.dificuldade = dificuldade  
    
    def apresentar_pista(self):
        print(f"Pista {self.nome}: {self.distancia} km, dificuldade {self.dificuldade}")

    def verificar_condicoes(self):
        print(f"Verificando condições da pista {self.nome}... Tudo pronto para a corrida!")


class Corrida:
    def __init__(self, pista, carros):
        self.pista = pista  
        self.carros = carros  
    
    def iniciar_corrida(self):
        print(f"A corrida na pista {self.pista.nome} começou!")
        distancia = int(round(self.pista.distancia))  
        
        for _ in range(distancia):  
            for carro in self.carros:
                carro.acelerar()

    def exibir_resultado(self):
        print("Resultados da corrida:")
        for carro in self.carros:
            print(f"{carro.modelo}: Velocidade final {carro.velocidade_atual} km/h")

carro1 = Carro("Ferrari", "F8", 340)
carro2 = Carro("Porsche", "911", 320)
pista1 = Pista("Autódromo Interlagos", 4.3, "Alta")

corrida = Corrida(pista1, [carro1, carro2])
pista1.apresentar_pista()
pista1.verificar_condicoes()
corrida.iniciar_corrida()
corrida.exibir_resultado()