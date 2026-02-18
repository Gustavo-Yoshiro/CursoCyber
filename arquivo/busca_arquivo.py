palavra = input('Qual palavra que voce deseja encontrar no arquivo: ')
with open("meu_arquivotxt", "r") as arquivo:
    texto_linha = arquivo.readlines()
for i in range(len(texto_linha)):
    if palavra in texto_linha[i]:
        print(f"A palavra que voce digitou está na linha {i+1}")
        break
else:
    print('Infelizmente a palavra que voce esta procurando nao esta no arquivo!')
'''Esse else é apenas se o loop terminar normalmente'''