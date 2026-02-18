def lista_Vendas(listaV):
    Total = 0
    maior = 0
    listMaior1000 = []
    for item in listaV:
        if item > maior :
            maior = item
        if item > 1000:
            listMaior1000.append(item)
        Total += item
    Media = Total / len(listaV)
    print(f'Esse foi o total de vendas {Total} reais, com a maior venda sendo de {maior} reais, a media foi de {Media:.2f} reias e as vendas acima de 1000 reais foram essas: {listMaior1000}')
    

lista = eval(input('Digite a lista: '))
lista_Vendas(lista)