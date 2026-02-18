import csv
with open('alunos.csv', 'w', newline="") as arquivo:
    escritor = csv.writer(arquivo)
    escritor.writerow(["Nome", "Idade", "Nota"])
    for i in range (3):
        nome = input("Digite o nome do aluno: ")
        idade= input('Digite a idade do aluno: ')
        nota = input("Digite a nota do aluno: ")
        
        escritor.writerow([nome, idade, nota])

with open('alunos.csv','r') as arquivo:
    leitor = csv.reader(arquivo)
    for linha in leitor:
        print(linha)