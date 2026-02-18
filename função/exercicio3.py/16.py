def calcula_preço_total(PFrete,Pproduto,Qntd):
    return PFrete + (Pproduto * Qntd)



Produto, qntd = map(float,input('Digite o preço do produto e a quantidade: ').split())
Frete = float(input('Digite o preço do frete: '))
print(calcula_preço_total(Frete,Produto,qntd))