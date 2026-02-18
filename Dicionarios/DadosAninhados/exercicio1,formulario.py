escolha = -1
Usuario = {}
while escolha != 0:
    escolha = int(input('O que voce quer fazer: \n 1. Cadastrar \n 2 . Ver cadastros \n 0.Sair\n Escolha: '))
    if escolha == 1:
        print('='*50)
        print('DADOS PESSOAIS')
        print('-'*50)
        Nome = input('Digite o nome do usuario: ')
        Usuario[Nome]= {}
        Usuario[Nome]["CPF"] = input('Digite o CPF do usuario(000.000.000-00): ')
        Usuario[Nome]['DataNascimento'] = input('Digite a data de nascimento : ')
        Usuario[Nome]['Sexo'] = input('Masc ou Fem: ')
        Usuario[Nome]['EstadoCivil']= input('Digite o estado civil: ')
        Usuario[Nome]['RendaMensal']= input('Digite a sua renda mensal: ')
        print('-'*50)
        print('ENDEREÇO')
        Usuario[Nome]['Endereço'] = {}
        Usuario[Nome]['Endereço']['Logradouro'] = input('Digite o logradouro: ')
        Usuario[Nome]['Endereço']['Numero'] = input('Digite o numero da residencia: ')
        Usuario[Nome]['Endereço']['Complento'] = input('Digite o complemento: ')
        Usuario[Nome]['Endereço']['estado'] = input('Digite o estado: ')
        Usuario[Nome]['Endereço']['Cidade'] = input('Digite a cidade: ')
        print('='*50)
        print('Usuário Cadastrado')
    # elif escolha == 2:
    #     for chave, valor in Usuario.items(): 
    #        print(chave) 
    #     user = input('Qual usuário deseja ver: ') 
    #     if user in Usuario: 
    #         print('='*50)
    #         print(f"Dados do usuário: {Usuario}")
    elif escolha == 0:
        break
    else:
        print('Escolha invalida')
        