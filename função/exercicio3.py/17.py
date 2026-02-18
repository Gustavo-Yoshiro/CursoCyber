def potencia(base,expoente):
    total = base
    for i in range (expoente - 1): 
        total = total * base
    return total


num, exp = map(int,input('Digite o numero e o expoente: ').split())
print(potencia(num,exp))