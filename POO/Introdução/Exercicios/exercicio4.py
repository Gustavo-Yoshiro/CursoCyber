class Calculadora:
    def __init__(self,numeros):
        self.numeros = numeros

    def somar(self):
        return sum(self.numeros)
    
    def subtrair(self):
        subtracao = self.numeros[0]
        i = 1
        while i != len(self.numeros):
            subtracao = subtracao - self.numeros[i]
            i = i+1
        return subtracao
    
    def multiplicar(self):
        multipl = self.numeros[0]
        i = 1
        while i != len(self.numeros):
            multipl = multipl * self.numeros[i]
            i = i + 1
        return multipl

numeros = Calculadora([2,3,5])
print(numeros.somar(),'\n',numeros.subtrair(),'\n',numeros.multiplicar())