alunos = [
 {"nome": "Carlos", "notas": [6.0, 7.0, 8.0]},
 {"nome": "Lucia", "notas": [9.0, 8.5, 10.0]},
 {"nome": "Pedro", "notas": [5.0, 4.5, 6.0]}
]

for i in range(len(alunos)):
    total = 0
    for j in range(len(alunos[i]['notas'])):
        total += alunos[i]['notas'][j]
    if total/len(alunos[i]['notas']) > 7:
        print(f'{alunos[i]['nome']} passou')
    else:
        print(f'{alunos[i]['nome']} nao passou')
        
#         alunos = [
#     {"nome": "Carlos", "notas": [6.0, 7.0, 8.0]},
#     {"nome": "Lucia", "notas": [9.0, 8.5, 10.0]},
#     {"nome": "Pedro", "notas": [5.0, 4.5, 6.0]}
# ]

# for aluno in alunos:
#     total = sum(aluno['notas'])
#     media = total / len(aluno['notas'])
#     if media > 7:
#         print(f"{aluno['nome']} passou")
#     else:
#         print(f"{aluno['nome']} não passou")
