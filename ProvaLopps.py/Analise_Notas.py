def nota_aluno(lista):
    total = 0
    cont_abaixo7 = 0
    menor = 10
    for item in lista:
        if item < 7:
            cont_abaixo7 += 1
        if item < menor:
            menor = item
        total += item
    media =total/len(lista)
    if media >= 9:
        print('A')
    elif media < 9 and media >= 8:
        print('B')
    elif media < 8 and media >=7:
        print('C')
    else:
        print('D')
    
    print(f'A média desse aluno foi de {media:.2f} e essa foi a quantidade de notas abaixo de 7: {cont_abaixo7} e a menor nota foi a {menor}')


lista = eval(input('Digite a lista de notas (ex: [XX.XX, YY.YY, ZZ.ZZ]): '))
nota_aluno(lista)