Palavra, Sufixo = input('Digite a palavra e um Sufixo para ver se ela termina: ').split()
if Palavra.endswith(Sufixo):
    print('Sim ela é Sufixo')
else:
    print('Ela nao é Sufixo')