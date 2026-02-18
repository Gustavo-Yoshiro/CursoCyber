import json
'''Def mudar config , o arquivo já ta criado tlg eu criei'''
with open('config.json','r') as arquivo:
    dados = json.load(arquivo)
    for nome, dado in dados.items():
        print(f'{nome}: {dado}')
with open('config.json','w')as arquivo:
    dicionario = {
    'tema': input('Digite o novo tema: '),
    'idioma': input('Digite o novo idioma: '),
    'permissoes': input('Digite a condição da permissão: ')
    }
    json.dump(dicionario,arquivo)