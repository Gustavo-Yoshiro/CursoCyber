class ContaCorrente:
    def __init__(self,saldo):
        self.__saldo = saldo
    
    def get_saldo(self):
        return self.__saldo
    
    def set_saldo(self,novo_saldo):
        if novo_saldo > 0:
            self.__saldo = novo_saldo
        elif self.__saldo == novo_saldo:
            print('Saldo equivalente ao já salvo!')
        else:
            print("Não permitido saldo negativo!")

            


conta1= ContaCorrente(0)

conta1.set_saldo(-199)
print(conta1.get_saldo())



'''
class Conta:
    def __init__(self, saldo):
        self.__saldo = saldo

    @property
    def saldo(self): 
        return self.__saldo

    @saldo.setter
    def saldo(self, valor): 
        if valor > 0:
            self.__saldo += valor
        else:
            print("Valor inválido! Insira um número positivo.")

conta = Conta(100)
conta.saldo = 50  
print(conta.saldo)  

conta.saldo = -20  '''