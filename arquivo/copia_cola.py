with open("meu_arquivotxt", "r") as arquivo:
    texto = arquivo.read()
with open("copia", "w") as arquivo:
    arquivo.write(texto)
