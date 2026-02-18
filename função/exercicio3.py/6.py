def contar_palavras(frase):
    palavras = frase.split()
    return len(palavras)
frase = input("Digite uma frase: ")
quantidade = contar_palavras(frase)
print(f"A quantidade de palavras na frase é: {quantidade}")
