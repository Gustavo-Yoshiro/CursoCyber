nome = input('Digite seu nome: ')
idade = int(input('Digite sua idade: '))
cidade = input('Digite sua cidade: ')
dicionario = {'Nome': nome, 'Idade': idade, 'Cidade': cidade}

print(f'O usuário {dicionario['Nome']} tem {dicionario["Idade"]} anos e mora na cidade de {dicionario["Cidade"]}')
