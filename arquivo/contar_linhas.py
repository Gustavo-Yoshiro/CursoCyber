with open("meu_arquivotxt", "r") as arquivo:
    texto = arquivo.readlines()
    linhas = len(texto)
    print(f'O numero de linhas no texto é de {linhas} linha(s)')
