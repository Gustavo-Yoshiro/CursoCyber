def convertersegundos(segundos):
    horas = segundos // 3600
    segundos %=  3600
    minutos = segundos // 60
    segundos %= 60
    return (f'{horas} horas, {minutos} minutos e {segundos} segundos')



seg = int(input('Quantos segundos no total: '))
print(convertersegundos(seg))