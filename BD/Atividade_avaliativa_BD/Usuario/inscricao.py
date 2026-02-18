import sqlite3
conexao = sqlite3.connect('Eventos.db')
cursor = conexao.cursor()

def inscricao():
    try:
        
    except Exception as e:
        print("Ocorreu um erro ao imprimir os eventos: ", e)
    finally:
        conexao.close()