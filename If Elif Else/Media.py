nota1= float(input('Qual a nota da primeira prova: '))
nota2= float(input('Qual a nota da segunda prova: '))
nota3= float(input('Qual a nota da terceira prova: '))
media = (nota1 + nota2 + nota3) / 3
print(f'Sua media é : {media:.2f}')
if media >=9:
    print('Excelente')
elif media >=  7:
    print('Passou')
elif media < 7:
    print('Reprovado ou PF')