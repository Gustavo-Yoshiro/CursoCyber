
tupla = tuple(map(int, input('Digite 3 números separados por espaços: ').split()))

a, b, c = tupla

menor = a
num = b
maior = c

if menor > num:
    menor, num = num, menor

if menor > maior:
    menor, maior = maior, menor

if num > maior:
    num, maior = maior, num

print(f'Menor: {menor}, Intermediário: {num}, Maior: {maior}')
