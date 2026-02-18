def soma_dos_quadrados(numero):
    total = 0
    for i in range (numero + 1):
        total += i ** 2
    return total


n = int(input("Digite o numero: "))
print(soma_dos_quadrados(n))