def validar_idades(lista_idades):
    lista_Idade_Valida = []
    cont_Idade_invalida = 0
    total = 0
    for item in lista_idades:
        if item > 0 and item < 120:
            lista_Idade_Valida.append(item)
            total += item
        else:
            cont_Idade_invalida += 1
    print(f'Essa é a lista de idades válidas: {lista_Idade_Valida}, sendo essa a média {(total/len(lista_Idade_Valida)):.2f} e esse é o número de idades inválidas tiradas: {cont_Idade_invalida}')


lista = eval(input('Digite a lista: '))
validar_idades(lista)