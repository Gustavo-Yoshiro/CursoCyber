import sqlite3

def cadastrar_gestor():
    conexao = sqlite3.connect('Eventos.db')
    cursor = conexao.cursor()
    try:
        nome = input('Digite seu nome: ')
        cpf = input('Digite seu CPF: ')
        data_nascimento = input("Digite sua data de nascimento (DD/MM/AAAA): ")
        telefone = input('Digite seu telefone: ')
        email = input('Digite seu email: ')
        senha = input('Digite a senha do seu cadastro: ')
        cursor.execute("INSERT INTO Gestor (Nome, Email, Data_nascimento, Telefone, Senha, CPF) VALUES (?, ?, ?, ?, ?, ?)", 
                       (nome, email, data_nascimento, telefone, senha, cpf))
        conexao.commit()
        print("Usuário cadastrado com sucesso!")
    except Exception as e:
        print("Ocorreu um erro: ", e)
    finally:
        conexao.close()

cadastrar_gestor()