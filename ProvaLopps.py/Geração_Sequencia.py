def gerar_sequencia_personalizada(inicio, fim, regra,lista):
    if regra == 1:
        for i in range(len(lista)):
            if i + 1 >= inicio and i+1 < fim:
                lista[i] = lista[i] * 2
        print(lista)
    elif regra == 2:
        for i in range(len(lista)):
            if i + 1 >= inicio and i+1 < fim:
                lista[i] = lista[i] ** 2
        print (lista)
    elif regra == 3:
        for i in range(len(lista)):
            if i + 1 >= inicio and i+1 < fim:
                lista[i] = lista[i] + 10
        print (lista)
    elif regra == 4:
        for i in range(len(lista)):
            if i + 1 >= inicio and i+1 < fim:
                lista[i] = lista[i] - 5
        print (lista)
    else:
        print('Regra não deferida')

lista = eval(input("Digite a lista(ex: [XX.XX, YY.YY, ZZ.ZZ]): "))
rgra = int(input(''' Digite a regra que quer usar:
1. Dobrar
2. Elevar a 2
3. Somar 10
4. Subtrair 5
'''))
ini = int(input('Digite o inicio que você quer fazer a modificação: '))
final = int(input('Digite o final da transformação: '))
gerar_sequencia_personalizada(ini,final,rgra,lista)