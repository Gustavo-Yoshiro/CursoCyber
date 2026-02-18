import sqlite3

conexao = sqlite3.connect('contatos_exercicio1.db')
cursor = conexao.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS contatos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        apelido TEXT,
        telefone TEXT NOT NULL
    )
    
''')

conexao.commit()

while True:
    escolha = input("O que desejas fazer: \n1. Adicionar contato\n2. Listar contatos\n3. Excluir contato\n0. Sair\n")
    
    if escolha == '1':
        nom = input('Digite o nome do contato: ')
        apelid = input('Digite o apelido do contato: ')
        telefon = input('Digite o telefone do contato: ')

        cursor.execute("INSERT INTO contatos (nome, apelido, telefone) VALUES (?, ?, ?)", (nom, apelid, telefon))
        conexao.commit()

    elif escolha == '2':
        cursor.execute("SELECT * FROM contatos")
        contatos = cursor.fetchall()
        print("Contatos no banco de dados:", contatos)

    elif escolha == '3':
        cursor.execute("SELECT * FROM contatos")
        contatos = cursor.fetchall()
        print("Contatos no banco de dados:", contatos)
        id_exclu = int(input('Digite o ID que deseja excluir: '))
        cursor.execute("DELETE FROM contatos WHERE id = ?", (id_exclu,))
        conexao.commit()
    elif escolha == '0':
        conexao.close()
        break
    else:
        print('Escolha inválida, digite novamente!')
