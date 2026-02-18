Frase = input('Digite uma frase extensa: ')
QuerRemover, NovasPalavras = (input('Digite a palavra a qual quer substituir e a nova palavra: ').split())
print(f'Nova frase : {Frase.replace(QuerRemover, NovasPalavras)}')