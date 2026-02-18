with open ("meu_arquivotxt", "r") as arquivo:
    texto = arquivo.read().strip()
    numero_de_palavras = len(texto.split())
print(f'O numero de palavras no texto é de {numero_de_palavras}')