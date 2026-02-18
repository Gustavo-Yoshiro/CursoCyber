moedas = { 'USD': 5.0, 'EUR': 6.0}
moeda = input('Qual moeda deseja fazer a conversão USD ou EUR: ')
moeda = moeda.upper()
if moeda == 'USD':
    valor = float(input('Digite o valor em reais: '))
    print(f'Voce tem {valor/moedas["USD"]:.2f} dolares')
elif moeda == 'EUR':
    valor = float(input('Digite o valor em reais: '))
    print(f'Voce tem {valor/moedas["EUR"]:.2f} euros')
else:
    print('opçao invalida')