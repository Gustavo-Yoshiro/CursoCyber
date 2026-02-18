def calcular_juros_compostos(total, juros, tempo):
    return total * (1 + juros) ** tempo


capital_Inicial = float(input('Digite a quantidade de dinheiro: '))
juro = float(input('Digite a quantidade de juros: '))
juro /= 100
temp = float(input('Digite a quantidade de tempo em meses: '))
print(calcular_juros_compostos(capital_Inicial,juro,temp))