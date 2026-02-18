import sqlite3
import datetime

conexao = sqlite3.connect('escola_exercicio2.db')
cursor = conexao.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS Aluno (
        ID INTEGER PRIMARY KEY AUTOINCREMENT,
        Nome TEXT NOT NULL,
        DataNascimento TEXT NOT NULL
    );
''')
cursor.execute('''
    CREATE TABLE IF NOT EXISTS Curso (
        ID INTEGER PRIMARY KEY AUTOINCREMENT,
        Nome TEXT NOT NULL,
        Duração TEXT
    );
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS Matricula (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        aluno_id INTEGER,
        curso_id INTEGER,
        data_matricula TEXT,
        FOREIGN KEY (aluno_id) REFERENCES Aluno(id),
        FOREIGN KEY (curso_id) REFERENCES Curso(id)
    );
''')

conexao.commit()
def adicionar_curso():
    nome = input('Digite o nome do curso: ')
    duracao = input('Digite a duração do curso: ')
    cursor.execute("INSERT INTO Curso (Nome, Duração) VALUES (?, ?)", (nome, duracao))
    conexao.commit()
    curso_id = cursor.lastrowid  
    return curso_id

def print_cursos():
    print('Cursos no banco de dados:')
    cursor.execute("SELECT * FROM Curso")
    cursos = cursor.fetchall()  
    for curso in cursos:
        print(f"ID: {curso[0]}, Nome: {curso[1]}, Duração: {curso[2]}")


while True:
    escolha = input("O que desejas fazer: \n1. Adicionar aluno\n2. Adicionar curso\n3. Listar alunos\n4.Listar cursos\n5.Excluir alunos\n6.Excluir cursos\n0. Sair\n")
    
    if escolha == '1':
        nome = input('Digite o nome do aluno: ')
        data_nascimento = input('Digite a data de nascimento do aluno: ')
        cursor.execute("INSERT INTO Aluno (Nome, DataNascimento) VALUES (?, ?)", (nome, data_nascimento))
        aluno_id = cursor.lastrowid 
        
        print_cursos()
        curso = input("Digite id do curso do aluno:(Caso não tenha digite 0) ")
        data_matricula = datetime.datetime.now()
        if curso == '0':
            curso_id = adicionar_curso()
            cursor.execute("INSERT INTO Matricula (aluno_id,curso_id,data_matricula) VALUES (?,?,?)",(aluno_id,curso_id,data_matricula))
        else:
            cursor.execute("INSERT INTO Matricula (aluno_id,curso_id,data_matricula) VALUES (?,?,?)",(aluno_id,curso,data_matricula))
        conexao.commit()

    elif escolha == '2':
        adicionar_curso()

    elif escolha == '3':
        cursor.execute("SELECT * FROM Aluno")
        aluno = cursor.fetchall()
        print("Livros no banco de dados:", aluno)

    elif escolha == '4':
        print_cursos()

    elif escolha == '5':
        cursor.execute("SELECT id, nome FROM Aluno")
        aluno = cursor.fetchall()
        if aluno:
            print("Alunos no banco de dados:")
            for aluno in aluno:
                print(f"ID: {aluno[0]}, Nome: {aluno[1]}")
            
            id_excluir = int(input('Digite o ID do aluno que deseja excluir: '))
            cursor.execute("DELETE FROM Aluno WHERE id = ?", (id_excluir,))
            cursor.execute("DELETE FROM Matricula WHERE aluno_id = ?", (id_excluir,))
            conexao.commit()
            print("Aluno excluído com sucesso!")
        else:
            print("Nenhum aluno encontrado.")

    elif escolha == '6':
        cursor.execute("SELECT id, nome FROM Curso")
        curso = cursor.fetchall()
        if curso:
            print("Cursos no banco de dados:")
            for curso in curso:
                print(f"ID: {curso[0]}, Nome: {curso[1]}")
            
            id_excluir = int(input('Digite o ID do curso que deseja excluir: '))
            cursor.execute("DELETE FROM Curso WHERE id = ?", (id_excluir,))
            cursor.execute("DELETE FROM Matricula WHERE curso_id = ?", (id_excluir,))
            conexao.commit()
            print("Curso excluído com sucesso!")
        else:
            print("Nenhum curso encontrado.")

    elif escolha == '0':
        conexao.close()
        break
    else:
        print('Escolha inválida, digite novamente!')
