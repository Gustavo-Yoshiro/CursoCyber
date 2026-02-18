tarefas = []

escolha = -1
while escolha != 0:
    escolha = int(input('O que desejas fazer: \n 1.Adicionar tarefa \n 2.Marcar como concluida \n 3.Mostrar tarefas \n 0.Sair\n'))
    if escolha == 1:
        posicao = len(tarefas)
        tarefa = (str(posicao+1)+ '. ' +input('Digite a tarefa: '))
        tarefas.append(tarefa)
        print('='*50)
    elif escolha == 2:
        remova= int(input('Qual elemento quer remover: '))
        tarefas.pop(remova-1)
        for i in range(len(tarefas)): 
            tarefa = tarefas[i].split('. ', 1)[1]  #pega a tarefa sem numero
            tarefas[i] = str(i + 1) + '. ' +  tarefa #adiciona a tarefa com um indice
            print('='*50)
    elif escolha == 3:
        print('='*50)
        for i in range(len(tarefas)):
            print(tarefas[i])
        print('='*50)
    
    
