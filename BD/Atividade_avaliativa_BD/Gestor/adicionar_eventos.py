import sqlite3
conexao = sqlite3.connect('Eventos.db')
cursor = conexao.cursor()

def adicionar_eventos():
    try:
        nome = input("Digite o nome do evento: ")
        data = input("Digite a data do evento(DD/MM/AAAA): ")
        hora = input('Digite o horário do evento: ')
        local = input('Digite o local do evento: ')
        valor = input("Digite o valor do evento: ")
        cursor.execute("INSERT INTO Evento (Nome, Data_, Hora, Local_, Valor) VALUES (?, ?, ?, ?, ?)", 
                        (nome, data, hora, local, valor))
        conexao.commit()
        print("Evento cadastrado com sucesso!")
    except Exception as e:
        print("Ocorreu um erro: ", e)
    finally:
        conexao.close()
adicionar_eventos()