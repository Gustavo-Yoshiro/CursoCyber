def contar_caracter(frase,caracter):
    return frase.count(caracter)

string = input('Digite a frase: ')
caracter = input('Digite o caracter que desejas contar: ')
print(contar_caracter(string,caracter))