import sqlite3

conexao = sqlite3.connect('contatos_exercicio2.db')
cursor = conexao.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS contatos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        apelido TEXT
    );
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS telefone (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        telefone TEXT NOT NULL,
        contatos_id INTEGER,
        FOREIGN KEY (contatos_id) REFERENCES contatos(id)
    );
''')

conexao.commit()

while True:
    escolha = input("O que desejas fazer: \n1. Adicionar contato\n2. Listar contatos\n3. Excluir contato\n0. Sair\n")
    
    if escolha == '1':
        nome = input('Digite o nome do contato: ')
        apelido = input('Digite o apelido do contato (opcional): ')
        telefone = input('Digite o telefone do contato: ')
        
        cursor.execute("INSERT INTO contatos (nome, apelido) VALUES (?, ?)", (nome, apelido))
        contato_id = cursor.lastrowid  

        cursor.execute("INSERT INTO telefone (telefone, contatos_id) VALUES (?, ?)", (telefone, contato_id))
        while True:
            escolha1 = input('Possui mais um telefone?\nEscolha:(s/n) ')
            if escolha1.lower()== 's':
                telefone_mais = input('Digite o telefone adicional: ')
                cursor.execute("INSERT INTO telefone (telefone, contatos_id) VALUES (?, ?)", (telefone_mais, contato_id))
            elif escolha1.lower() == 'n':
                break
            else:
                print('Escolha inválida')
        conexao.commit()
        print("Contato adicionado com sucesso!")
    
    elif escolha == '2':
        cursor.execute('''
            SELECT c.id, c.nome, c.apelido, GROUP_CONCAT(t.telefone, ', ') AS telefones 
            FROM contatos c
            LEFT JOIN telefone t ON c.id = t.contatos_id
            GROUP BY c.id
        ''')
        contatos = cursor.fetchall()
        print("Contatos e seus telefones:")
        for contato in contatos:
            print(f"ID: {contato[0]}, Nome: {contato[1]}, Apelido: {contato[2]}, Telefones: {contato[3]}")

    elif escolha == '3':
        cursor.execute("SELECT id, nome FROM contatos")
        contatos = cursor.fetchall()
        if contatos:
            print("Contatos no banco de dados:")
            for contato in contatos:
                print(f"ID: {contato[0]}, Nome: {contato[1]}")
            
            id_excluir = int(input('Digite o ID do contato que deseja excluir: '))
            cursor.execute("DELETE FROM telefone WHERE contatos_id = ?", (id_excluir,))
            cursor.execute("DELETE FROM contatos WHERE id = ?", (id_excluir,))
            conexao.commit()
            print("Contato excluído com sucesso!")
        else:
            print("Nenhum contato encontrado.")
    
    elif escolha == '0':
        conexao.close()
        print("Até logo!")
        break
    
    else:
        print('Escolha inválida, digite novamente!')
