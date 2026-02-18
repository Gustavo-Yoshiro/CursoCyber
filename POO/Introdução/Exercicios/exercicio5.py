class Banco:
    def __init__(self,valor):
        self.valor = valor
    
    def saldo(self):
        print(self.valor)

    def sacar(self, valor):
        if valor > self.valor:
            print('Saldo insuficiente!')
        else:
            print('Valor sacado')
            self.valor = self.valor - valor
    
    def depositar(self,valor):
        self.valor = self.valor + valor
        print(f'{valor}, depositado!')
    

banco1 = Banco(0)
banco1.depositar(1000)
banco1.sacar(3000)
banco1.sacar(500)
banco1.saldo()
