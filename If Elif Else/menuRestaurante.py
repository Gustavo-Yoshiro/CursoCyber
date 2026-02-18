''' def Caviar():
    print("Quantos pratos vai querer?")
    qnt = int(input())
    Mais = input('Vai querer algo mais Y/N')
    if Mais == 'Y': 
        escolha= input('1. Caviar \n 2. file \n 3. Prato da Casa \n 4. Agua \n5. Suco\n 6. Refri')
        switch_case(escolha)
    else:
        return 0

def opcao_b():
    print("Opção B selecionada")

def opcao_c():
    print("Opção C selecionada")

def switch_case(escolha):
    casos = {
        1: Caviar,
        2: opcao_b,
        3: opcao_c
    }

    casos.get(opcao, lambda: print("Opção inválida"))()

opcao = int(input("Digite a opção desejada: ")) 
switch_case(opcao)'''



print('Selecione uma comida:')
print('==============================')
print(' 1. Caviar - 100R$ \n 2. Prato da Casa - 20 R$')
Comida = int(input())
Total = 0
if Comida == 1:
    qnt = int(input(' Quantos?\n'))
    Total = Total + (qnt * 100)
else:
    qnt = int(input(' Quantos?\n'))
    Total = Total + (qnt * 20)

print('Selecione uma Bebida: ')
print('================================')
print(' 1. Agua - 3R$\n 2. Refri - 5R$')
Bebida = int(input())
if Bebida == 1:
    qnt = int(input(' Quantos?\n'))
    Total = Total + (qnt * 3)
else:
    qnt = int(input(' Quantos?\n'))
    Total = Total + (qnt * 5)
#ctrl d seleciona var iguais
print(f' A conta deu {Total} Reais')