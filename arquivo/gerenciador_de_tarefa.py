def adicionar_tarefa():
    try:
        with open ('gerenciador_tarefa.txt','a') as arquivo:
            tarefa = input('Escreva a tarefa que deseja adicionar: ')
            arquivo.write(tarefa + '\n')
    except:
        with open ('gerenciador_tarefa.txt','w') as arquivo:
            tarefa = input('Escreva a tarefa que deseja adicionar: ')
            arquivo.write(tarefa)
        
def mostrar_Tarefas():
    try:
        with open('gerenciador_tarefa.txt', 'r') as arquivo:
            texto = arquivo.readlines()
            texto_enumerado = list(enumerate(texto, start=1))
            for linha in texto_enumerado:
                print(f"{linha[0]}. {linha[1].strip()}")
    except:
        print('Erro')

def marcar_concluida():
    opção_concluida = int(input('Digite qual tarefa deseja marcar como concluida: '))
    texto_limpo = []
    try:
        with open('gerenciador_tarefa.txt', 'r') as arquivo:
            texto = arquivo.readlines()
            for i in range(len(texto)):
                if opção_concluida != i+1:
                    texto_limpo.append(texto[i])
        with open('gerenciador_tarefa.txt', 'w') as arquivo:
            for i in texto_limpo:
                arquivo.write(i)
    except:
        print('Erro')
    
    
try:  
    while True:
        opção = input(
            'O que deseja fazer:\n1. Adicionar tarefa\n2. Marcar como concluida\n Escolha:')
        if opção =='1':
            adicionar_tarefa()
            continue
        elif opção == '2':
            mostrar_Tarefas()
            marcar_concluida()
            continue
        else:
            break
except:
    print('Erro')