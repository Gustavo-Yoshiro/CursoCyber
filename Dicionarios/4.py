Paises = {'Brasil': 'Brasília','Estados Unidos':'Washington, D.C.','Japão': 'Tóquio', 'França': 'Paris','Austrália': 'Canberra'}


for chave in Paises:
    print(chave)
    escolha = input('Deseja ver a capital? s/n: ')
    escolha.lower()
    if escolha == 's':
        print(Paises[chave])
    elif escolha == 'n':
        print('OK')
    else:
        print('Opção invalida')
    


