tupla = tuple(map(int,input('Digite os numeros da tupla separados por espaço').split()))
for i, c in enumerate(tupla): #enumera itens
    print((i +1),c)