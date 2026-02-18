def pontuaçãoAtletas(lista):
    menor = 99
    maior = 0
    lista_pontuacao = lista
    for pontuação in lista_pontuacao:
        if pontuação < menor :
            menor = pontuação
        elif pontuação> maior:
            maior = pontuação
    soma = 0
    for pontuação in lista_pontuacao:
        if pontuação != maior and pontuação != menor:
            soma += pontuação

    media = soma / 4

    if media >= 8.5:
        print('Classificado')
    else:
        print("Desclassificado")
        
        
lista = eval(input('Digite a lista: '))
pontuaçãoAtletas(lista)