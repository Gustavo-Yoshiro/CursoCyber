estoque = {}
escolha = -1
while escolha != 0:
    print('='*50)
    escolha = int(input('O que voce quer fazer: \n 1. Adicionar/Listar/Remover Produtos \n 2 . Atualizar quantidades \n 3. Consultar Valor em estoque \n 0.Sair\n Escolha: '))
    if escolha == 1:
        print('-'*50)
        escolha2 = int(input('1. Adicionar produto \n 2. Listar Produtos \n 3. Remover produtos\n Escolha:'))
        print('-'*50)
        if escolha2 == 1:
            produto = input('Qual o nome do produto: ')
            estoque[produto] = {}
            estoque[produto]['Quantidade'] = int(input("Digite a quantidade em estoque: "))
            estoque[produto]['Preço'] = float(input('Digite o preço: '))
            print('='*50)
        elif escolha2 == 2:
            if not estoque: 
                print('Estoque vazio.') 
                print('='*50)
            else: 
                print('Produtos no estoque:') 
                for produto, dados in estoque.items(): 
                    print(f"{produto}: Quantidade - {dados['Quantidade']}, Preço - {dados['Preço']}")
                print('='*50)
        elif escolha2 ==3:
            for produto in estoque:
                print(produto)
            remover = input('Qual produto deseja remover: ')
            if remover in estoque: 
                del estoque[remover]
                print(f'Produto {remover} removido com sucesso.') 
                print('='*50)
            else: 
                print('Produto não encontrado.')
                print('='*50)
        else:
            print('Escolha invalida')
            print('='*50)
    elif escolha ==2:
        for produto in estoque:
            print(produto)
        atualizar = input("Qual o produto que desejas atualizar a quantidade: ")
        for produto, dados in estoque.items():
            if produto == atualizar:
                print(dados['Quantidade'])
                dados["Quantidade"] = int(input(('Qual a nova quantidade em estoque: ')))
                print('='*50)
    elif escolha == 3:
        for produto, dados in estoque.items():
            print(produto)
            print(f'O valor em estoque deste produto é: {dados["Quantidade"] * dados["Preço"]:.2f} R$')
            print('='*50)
    elif escolha == 0:
        break
    else:
        print('Escolha invalida')
        