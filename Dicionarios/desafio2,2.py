palavras = {}
apareceu1 = []
frase = input('Digite a frase: ')
frase = frase.split()
maior = 0
for chave in frase:
    palavras[chave] = palavras.get(chave,0) + 1

for chave, valor in palavras.items():
    if valor > maior:
        maior = valor

for chave,valor in palavras.items():
    if valor == maior:
        print(f'A palavra mais usada foi a {chave}')
    if valor == 1:
        apareceu1.append(chave)
print(f'As palavras que apareceram somente uma vez foram essas: {apareceu1}')
