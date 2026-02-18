total = 0
alunos = {}
for i in range (3):
    aluno = input('Digite o nome do aluno: ')
    nota = float(input('Digite a nota dele: '))
    alunos[aluno] = nota #edita se existir e add se nao existir
    total += nota
print(f'A media dos 3 alunos é : {total/len(alunos):.2f}')
print(alunos)