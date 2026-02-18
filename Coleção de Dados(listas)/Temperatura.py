temperaturas = list(map(float, input('Digite a temperatura dos últimos 7 dias, separando-as por espaços: ').split(' ')))
menor = temperaturas[0]
maior = temperaturas[0]
media = 0
for temp in temperaturas :
    media += temp
    if temp > maior:
        maior = temp
    elif temp < menor:
        menor = temp
media = media / len(temperaturas)
print(f'A maior temperatura foi de : {maior} a menor : {menor} e a media foi de {media:.2f}')
for temp in temperaturas:
    print("|" * int(temp) + str(temp))