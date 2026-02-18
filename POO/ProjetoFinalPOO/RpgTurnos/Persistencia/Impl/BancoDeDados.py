import sqlite3

class BancoDeDados:
    def __init__(self, nome_bd="rpg_game.db"):
        self.nome_bd = nome_bd

    def conectar(self):
       
        return sqlite3.connect(self.nome_bd)

    def criarBanco(self):
        
        try:
            con = self.conectar()
            cursor = con.cursor()

            cursor.execute("""
            CREATE TABLE IF NOT EXISTS classes_personagem (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                habilidade_especial TEXT NOT NULL,
                ataque_bonus INTEGER DEFAULT 0,
                vida_bonus INTEGER DEFAULT 0,
                defesa_bonus INTEGER DEFAULT 0
            );
            """)

            cursor.execute("""
            CREATE TABLE IF NOT EXISTS personagens (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                classe_id INTEGER NOT NULL,
                nivel INTEGER DEFAULT 1,
                experiencia INTEGER DEFAULT 0,
                vida INTEGER NOT NULL,
                ataque INTEGER NOT NULL,
                defesa INTEGER NOT NULL,
                pontos_atributo INTEGER DEFAULT 0,
                forca INTEGER DEFAULT 10,
                inteligencia INTEGER DEFAULT 10,
                agilidade INTEGER DEFAULT 10,
                ouro INTEGER DEFAULT 20,
                FOREIGN KEY (classe_id) REFERENCES classes_personagem(id) ON DELETE CASCADE
            );
            """)

            cursor.execute("""
            CREATE TABLE IF NOT EXISTS inimigos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                tipo TEXT,
                nivel INTEGER DEFAULT 1,
                vida INTEGER NOT NULL,
                ataque INTEGER NOT NULL,
                defesa INTEGER NOT NULL,
                forca INTEGER NOT NULL,
                inteligencia INTEGER NOT NULL,
                agilidade INTEGER NOT NULL,
                fase INTEGER NOT NULL
            );
            """)

            cursor.execute("""
            CREATE TABLE IF NOT EXISTS partida (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                jogador_id INTEGER,
                fase_atual INTEGER NOT NULL,
                data_ultima_salvamento TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (jogador_id) REFERENCES personagens(id)
            );
            """)

            cursor.execute("""
            CREATE TABLE loja (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                item TEXT NOT NULL,
                preco INTEGER NOT NULL CHECK (preco = 10) -- Restringe o preço a 10
            );
            """)
            con.commit()
        except sqlite3.Error as erro:
            print("Erro ao criar o banco:", erro)
        finally:
            con.close()

    def executar(self, sql, parametros=()):
        
        try:
            con = self.conectar()
            cursor = con.cursor()
            cursor.execute(sql, parametros)
            con.commit()
        except sqlite3.Error as erro:
            print("Erro ao executar SQL:", erro)
        finally:
            con.close()

    def executarQuery(self, sql, parametros=()):
        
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
    
    def atualizar_jogador(self, jogador_id, campos):
        
        try:
            con = self.conectar()
            cursor = con.cursor()
            
            sets = ", ".join([f"{k} = ?" for k in campos.keys()])
            valores = list(campos.values()) + [jogador_id]
            
            sql = f"UPDATE personagens SET {sets} WHERE id = ?"
            cursor.execute(sql, valores)
            con.commit()
            return True
        except sqlite3.Error as erro:
            print("Erro ao atualizar jogador:", erro)
            return False
        finally:
            con.close()

    
    
