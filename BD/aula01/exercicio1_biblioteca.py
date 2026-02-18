import sqlite3

conexao = sqlite3.connect('biblioteca_exercicio1.db')
cursor = conexao.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS livro (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        editora TEXT,
        ano_lancamento TEXT NOT NULL,
        genero TEXT
    );
''')
cursor.execute('''
    CREATE TABLE IF NOT EXISTS autor (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        AnoNascimento INTEGER
    );
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS LivroAutor (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        autor_id INTEGER,
        livro_id INTEGER,
        FOREIGN KEY (autor_id) REFERENCES autor(id),
        FOREIGN KEY (livro_id) REFERENCES livro(id)
    );
''')

conexao.commit()
def adicionar_autor():
    nome = input('Digite o nome do autor: ')
    ano_nascimento = input('Digite o ano de nascimento do autor: ')
    cursor.execute("INSERT INTO autor (nome, AnoNascimento) VALUES (?, ?)", (nome, ano_nascimento))
    conexao.commit()
    autor_id = cursor.lastrowid  
    return autor_id

def print_autores():
    print('Autores no banco de dados:')
    cursor.execute("SELECT * FROM autor")
    autores = cursor.fetchall()  
    for autor in autores:
        print(f"ID: {autor[0]}, Nome: {autor[1]}, Ano de Nascimento: {autor[2]}")


while True:
    escolha = input("O que desejas fazer: \n1. Adicionar livro\n2. Adicionar Autor\n3. Listar livros\n4.Listar Autores\n5.Excluir Livros\n6.Excluir autores\n0. Sair\n")
    
    if escolha == '1':
        nome = input('Digite o nome do livro: ')
        ano_lancamento = input('Digite o ano de lançamento do livro: ')
        editora = input('Digite a editora: ')
        genero = input('Digite o genero do livro: ')
        cursor.execute("INSERT INTO livro (nome, editora, ano_lancamento, genero) VALUES (?, ?,?,?)", (nome, editora,ano_lancamento,genero))
        livro_id = cursor.lastrowid 
        
        print_autores()
        autor = input("Digite id do autor do livro:(Caso não tenha digite 0) ")
        if autor == '0':
            autor_id = adicionar_autor()
            cursor.execute("INSERT INTO LivroAutor (autor_id,livro_id) VALUES (?,?)",(autor_id,livro_id))
        while True:
            escolha1 = input('Possui mais um autor?\nEscolha:(s/n)')
            if escolha1 == 's':
                print_autores()
                autor_mais = input('Digite o id do autor: ')
                cursor.execute("INSERT INTO LivroAutor (autor_id,livro_id) VALUES (?,?)",(autor_mais,livro_id))
            elif escolha1 == 'n':
                break
            else:
                print('Escolha invalida!')
        conexao.commit()

    elif escolha == '2':
        adicionar_autor()

    elif escolha == '3':
        cursor.execute("SELECT * FROM livro")
        livro = cursor.fetchall()
        print("Livros no banco de dados:", livro)

    elif escolha == '4':
        print_autores()

    elif escolha == '5':
        cursor.execute("SELECT id, nome FROM livro")
        livro = cursor.fetchall()
        if livro:
            print("Livros no banco de dados:")
            for livro in livro:
                print(f"ID: {livro[0]}, Nome: {livro[1]}")
            
            id_excluir = int(input('Digite o ID do livro que deseja excluir: '))
            cursor.execute("DELETE FROM livro WHERE id = ?", (id_excluir,))
            cursor.execute("DELETE FROM LivroAutor WHERE livro_id = ?", (id_excluir,))
            conexao.commit()
            print("Livro excluído com sucesso!")
        else:
            print("Nenhum livro encontrado.")

    elif escolha == '6':
        cursor.execute("SELECT id, nome FROM autor")
        autor = cursor.fetchall()
        if autor:
            print("Autores no banco de dados:")
            for autor in autor:
                print(f"ID: {autor[0]}, Nome: {autor[1]}")
            
            id_excluir = int(input('Digite o ID do autor que deseja excluir: '))
            cursor.execute("DELETE FROM autor WHERE id = ?", (id_excluir,))
            cursor.execute("DELETE FROM LivroAutor WHERE autor_id = ?", (id_excluir,))
            conexao.commit()
            print("Autor excluído com sucesso!")
        else:
            print("Nenhum autor encontrado.")

    elif escolha == '0':
        conexao.close()
        break
    else:
        print('Escolha inválida, digite novamente!')
