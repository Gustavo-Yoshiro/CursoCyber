import sqlite3

conexao = sqlite3.connect('Eventos.db')
cursor = conexao.cursor()

def print_eventos():
    try:
        
        cursor.execute("SELECT * FROM Evento")
        eventos = cursor.fetchall()
        for evento in eventos:
            print(evento)
    except Exception as e:
        print("Ocorreu um erro ao imprimir os eventos: ", e)
    finally:
        conexao.close()

 