with open("meu_arquivotxt", "r") as arquivo:
    texto = arquivo.read()
texto = texto.strip().lower()
pontuacao = '.,;:!?'
for caractere in pontuacao:
    texto = texto.replace(caractere, '')
palavras = texto.split()
print(sorted(palavras))    