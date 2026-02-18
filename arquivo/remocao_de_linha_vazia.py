with open("meu_arquivotxt", "r") as arquivo:
    texto_linha = arquivo.readlines()
linhas = []
for i in range(len(texto_linha)):
    if not texto_linha[i].strip():
        linhas.append(i)

texto_linha_limpo = []
for i in range(len(texto_linha)):
    if i not in linhas:
        texto_linha_limpo.append(texto_linha[i])

with open ("texto_limpo","w") as arquivo:
    for i in range(len(texto_linha_limpo)):
        arquivo.write(texto_linha_limpo[i])