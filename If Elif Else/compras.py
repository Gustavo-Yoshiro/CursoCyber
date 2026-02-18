ValorCompra = float(input(' Qual o valor de sua compra? \n'))
if ValorCompra <= 100:
    print('Sem desconto')
elif ValorCompra >100 and ValorCompra < 200:
    desconto = (ValorCompra * 5) / 100
    print(f' Voce tem um desconto de 5%, {desconto:.2f} Reais')
else:
    desconto = (ValorCompra * 10) / 100
    print(f' Voce tem um desconto de 10%, {desconto:.2f} Reais')