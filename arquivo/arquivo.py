with open ("meu_arquivotxt","w") as arquivo:
    arquivo.write('Hello word!\nAprendendo Python!')

with open("meu_arquivotxt",'r') as arquivo:
    mensagem = arquivo.read()
    print(mensagem)