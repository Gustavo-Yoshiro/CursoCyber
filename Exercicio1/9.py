Palavra, Prefixo = input('Digite a palavra e um prefixo para ver se ela começa: ').split()
if Palavra.startswith(Prefixo):
    print('Sim ela é prefixo')
else:
    print('Ela nao é prefixo')