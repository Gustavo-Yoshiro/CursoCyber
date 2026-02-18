with open("meu_arquivotxt", "r") as arquivo:
    texto = arquivo.read()
    arquivo.seek(0)
    texto_linha = arquivo.readlines()
n_linha = len(texto_linha)
texto = texto.strip()
texto = texto.lower()
palavras = texto.split()
caracter = 0
for i in palavras:
    caracter = caracter+len(i)
print(f'O numero de palavras no texto é de {len(palavras)} palavra(s), o numero de caracteres é de {caracter} caractere(s) e o de linhas é de {n_linha}')
