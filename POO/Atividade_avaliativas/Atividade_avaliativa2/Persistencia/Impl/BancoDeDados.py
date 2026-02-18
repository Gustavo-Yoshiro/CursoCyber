import sqlite3

class BancoDeDados:
    def __init__(self, nome_bd="Sistema_de_Pagamento.db"):
        self.nome_bd = nome_bd

    def conectar(self):
        return sqlite3.connect(self.nome_bd)

    def criarBanco(self):
        try:
            con = self.conectar()
            cursor = con.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS Usuario (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome TEXT NOT NULL,
                    cpf TEXT NOT NULL
                );
                           """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS Pagamento (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    data_hora TEXT NOT NULL,
                    valor REAL NOT NULL,
                    status TEXT NOT NULL, 
                    metodo_tipo TEXT NOT NULL, -- 'CartaoCredito', 'PayPal', 'TransferenciaBancaria'
                    metodo_id INTEGER NOT NULL, -- Referência ao método usado
                    usuario_id INTEGER, -- Pode ser NULL (se não for um usuário cadastrado)
                    FOREIGN KEY (usuario_id) REFERENCES Usuario(id) ON DELETE SET NULL
                );
                """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS CartaoCredito (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                numero TEXT NOT NULL,
                nome TEXT NOT NULL,
                data_validade TEXT NOT NULL,
                cvv TEXT NOT NULL
            );
                           """)

            cursor.execute("""
            CREATE TABLE IF NOT EXISTS PayPal (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT NOT NULL,
                senha TEXT NOT NULL
            );
            """)
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS TransferenciaBancaria (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                codigo_banco TEXT NOT NULL,
                conta_origem TEXT NOT NULL,
                conta_destino TEXT NOT NULL
            );
                           """)
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS UsuarioMetodoPagamento (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                usuario_id INTEGER NOT NULL,
                metodo_tipo TEXT NOT NULL, -- Ex: 'CartaoCredito', 'PayPal', 'TransferenciaBancaria'
                metodo_id INTEGER NOT NULL, -- Referência ao ID do método na tabela correspondente
                FOREIGN KEY (usuario_id) REFERENCES Usuario(id) ON DELETE CASCADE
            );

            """)
            con.commit()
        except sqlite3.Error as erro:
            print("Erro ao criar o banco:", erro)
        finally:
            con.close()

    def executar(self, sql, parametros):
        try:
            con = self.conectar()
            cursor = con.cursor()

            cursor.execute(sql, parametros)
            con.commit()
        except sqlite3.Error as erro:
            print("Erro ao executar SQL:", erro)
        finally:
            con.close()

    def executarQuery(self, sql, parametros):
        try:
            con = self.conectar()
            cursor = con.cursor()

            cursor.execute(sql, parametros)
            resultado = cursor.fetchall()  
            
            return resultado
        except sqlite3.Error as erro:
            print("Erro ao consultar o banco de dados:", erro)
            return None
        finally:
            con.close()  