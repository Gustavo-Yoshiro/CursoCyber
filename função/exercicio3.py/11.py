def converter_moedas(real,dolar,euro):
    return (f'O valor em folar é de {real * dolar} e o valor em euro é de {real * euro}')

Dinheiro = float(input('Digite a quantidade de reais: '))
EUA= float(input("Digite a cotação do dolar: "))
EMEA = float(input('E a cotação do euro: '))
print(converter_moedas(Dinheiro,EUA,EMEA))
