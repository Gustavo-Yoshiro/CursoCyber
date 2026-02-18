import datetime as dt
Total_Saldo = 0
lista_Receita = []
lista_Gasto_Alimentaçao = []
lista_Gasto_Lazer = []
lista_Gasto_Transporte = []
lista_Gasto_Outros = []


def Adicionar_Saldo(Receita):
    global Total_Saldo
    Total_Saldo += Receita
    agora = dt.datetime.now()
    Salvar_Histórico(Receita, agora, 0)
    
    
def Adicionar_Gasto(Gasto):
    global Total_Saldo
    Total_Saldo -= Gasto
    escolha = int(input(' 1. Alimentação \n 2. Lazer \n 3. Transporte \n 4. Outros\n Escolha: '))
    if escolha < 1 or escolha > 4:
        print('Opção nao valida')
    agora = dt.datetime.now()
    Gasto = -(Gasto)
    Salvar_Histórico(Gasto, agora, escolha)
    
    
def Salvar_Histórico(num, tempo, campo):
    global lista_Receita 
    global lista_Gasto_Alimentaçao 
    global lista_Gasto_Lazer 
    global lista_Gasto_Transporte 
    global lista_Gasto_Outros  
    if num > 0:
        lista_Receita.append(str(tempo) +' '+ str(num))
    else:
        if campo == 1:
            lista_Gasto_Alimentaçao.append(str(tempo) + ' '+ str(abs(num)))
        elif campo == 2:
            lista_Gasto_Lazer.append(str(tempo) + ' '+ str(abs(num)))
        elif campo == 3:
            lista_Gasto_Transporte.append(str(tempo) + ' '+ str(abs(num)))
        elif campo == 4:
            lista_Gasto_Outros.append(str(tempo) + ' '+ str(abs(num)))
        else:
            print('Campo invalido')
            
            
def imprimir_historico():
    global lista_Receita 
    global lista_Gasto_Alimentaçao 
    global lista_Gasto_Lazer 
    global lista_Gasto_Transporte 
    global lista_Gasto_Outros 
    print('='* 50)
    print('Receitas: ')
    for item in lista_Receita:
        print(item)
    print('='*50)
    print('')
    print('='*50)
    print('Gastos: ')
    print('-'*50)
    print('Alimentação: ')
    for item in lista_Gasto_Alimentaçao:
        print(item)
    print('-'*50)
    print('Lazer: ')
    for item in lista_Gasto_Lazer:
        print(item)
    print('-'*50)
    print('Transporte: ')
    for item in lista_Gasto_Transporte:
        print(item)
    print('-'*50)
    print('Outros: ')
    for item in lista_Gasto_Outros:
        print(item)
    print('='*50)


escolha = -1
while escolha != 0:
    print('='*50)
    print('Saldo:')
    print(Total_Saldo)
    print('='*50)
    escolha= int(input('O que deseja fazer: \n 1.Adicionar Saldo \n 2.Registrar Gasto \n 3.Imprimir histórico \n 0.Sair\n Escolha: '))
    if escolha == 1:
        add_Saldo = float(input('Digite a quantidade que deseja adicionar: '))
        Adicionar_Saldo(add_Saldo)
    elif escolha == 2:
        add_Gasto = float(input('Digite o valor gasto: '))
        Adicionar_Gasto(add_Gasto)
    elif escolha == 3:
        imprimir_historico()
    elif escolha == 0:
        break
    else:
        print('Opção não valida')