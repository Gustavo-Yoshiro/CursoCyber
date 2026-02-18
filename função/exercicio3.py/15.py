def Maior_3numeros(num1,num2,num3):
    maior = num1
    if maior < num2:
        maior = num2
    if maior < num3:
        maior = num3
    return maior

n1, n2, n3 = map(int,input('Digite os 3 numeros: ').split())
print(f'o maior numero é o :{Maior_3numeros(n1,n2,n3)}')