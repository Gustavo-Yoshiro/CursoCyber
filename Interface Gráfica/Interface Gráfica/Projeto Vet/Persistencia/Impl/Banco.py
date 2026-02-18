import sqlite3
from datetime import datetime
from utils.Criptografia import Criptografia

class BancoDeDados:
    def __init__(self, nome_bd="clinica_veterinaria.db"):
        self.nome_bd = nome_bd

    def conectar(self):
        """Estabelece conexão com o banco de dados"""
        return sqlite3.connect(self.nome_bd)

    def criarBanco(self):
        """Cria todas as tabelas necessárias para o sistema"""
        try:
            con = self.conectar()
            cursor = con.cursor()

            # Tabela de perfis de usuário
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS perfis (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL UNIQUE,
                descricao TEXT
            );
            """)

            # Tabela de usuários do sistema
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                senha_hash TEXT NOT NULL,
                nome TEXT NOT NULL,
                telefone TEXT,
                email TEXT,
                perfil_id INTEGER NOT NULL,
                data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (perfil_id) REFERENCES perfis(id)
            );
            """)

            # Tabela de tutores (clientes da clínica)
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS tutores (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                cpf TEXT NOT NULL UNIQUE,
                telefone TEXT NOT NULL,
                email TEXT,
                data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            """)

            # Tabela de espécies de animais
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS especies (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL UNIQUE
            );
            """)

            # Tabela de raças de animais
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS racas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                especie_id INTEGER NOT NULL,
                FOREIGN KEY (especie_id) REFERENCES especies(id)
            );
            """)

            # Tabela de pets (animais)
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS pets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                raca_id INTEGER NOT NULL,
                idade INTEGER,
                foto_path TEXT,
                tutor_id INTEGER NOT NULL,
                data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (raca_id) REFERENCES racas(id),
                FOREIGN KEY (tutor_id) REFERENCES tutores(id) ON DELETE RESTRICT
            );
            """)

            # Tabela de tipos de atendimento
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS tipos_atendimento (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL UNIQUE,
                descricao TEXT
            );
            """)

            # Tabela de atendimentos/consultas
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS atendimentos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                data DATE NOT NULL,
                hora TIME NOT NULL,
                descricao TEXT,
                diagnostico TEXT,
                tipo_atendimento_id INTEGER,
                pet_id INTEGER NOT NULL,
                veterinario_id INTEGER,
                atendente_id INTEGER,
                data_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (tipo_atendimento_id) REFERENCES tipos_atendimento(id),
                FOREIGN KEY (pet_id) REFERENCES pets(id) ON DELETE CASCADE,
                FOREIGN KEY (veterinario_id) REFERENCES usuarios(id),
                FOREIGN KEY (atendente_id) REFERENCES usuarios(id)
            );
            """)

            # Tabela de logs do sistema
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                acao TEXT NOT NULL,
                tabela_afetada TEXT NOT NULL,
                id_registro INTEGER,
                usuario_id INTEGER NOT NULL,
                data_hora TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                detalhes TEXT,
                FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
            );
            """)

            # Inserir dados iniciais
            self._inserir_dados_iniciais(cursor)

            con.commit()
        except sqlite3.Error as erro:
            print("Erro ao criar o banco:", erro)
            raise
        finally:
            con.close()

    def _inserir_dados_iniciais(self, cursor):
        """Insere dados básicos necessários para o sistema funcionar"""
        # Inserir perfis padrão
        perfis = [
            ('GERENTE', 'Acesso completo ao sistema'),
            ('VETERINARIO', 'Acesso a diagnósticos e consultas'),
            ('ATENDENTE', 'Acesso a cadastros e agendamentos')
        ]
        cursor.executemany("INSERT OR IGNORE INTO perfis (nome, descricao) VALUES (?, ?)", perfis)

        # Inserir espécies comuns
        especies = ['Cão', 'Gato', 'Ave', 'Roedor', 'Réptil']
        cursor.executemany("INSERT OR IGNORE INTO especies (nome) VALUES (?)", [(e,) for e in especies])

        # Inserir tipos de atendimento
        tipos = [
            ('Consulta', 'Consulta de rotina'),
            ('Emergência', 'Atendimento de emergência'),
            ('Cirurgia', 'Procedimento cirúrgico'),
            ('Vacinação', 'Aplicação de vacinas')
        ]
        cursor.executemany("INSERT OR IGNORE INTO tipos_atendimento (nome, descricao) VALUES (?, ?)", tipos)

        # Criar usuário admin padrão se não existir
        cursor.execute("SELECT id FROM usuarios WHERE username = 'admin'")
        if not cursor.fetchone():
            senha_hash = Criptografia.criptografar_senha("admin123")
            cursor.execute(
                "INSERT INTO usuarios (username, senha_hash, nome, perfil_id) VALUES (?, ?, ?, ?)",
                ('admin', senha_hash, 'Administrador', 1)  # 1 = ID do perfil GERENTE
            )

    def executar(self, sql, parametros=()):
        """Executa uma query que não retorna resultados (INSERT, UPDATE, DELETE)"""
        try:
            con = self.conectar()
            cursor = con.cursor()
            cursor.execute(sql, parametros)
            con.commit()
            return cursor.lastrowid
        except sqlite3.Error as erro:
            print("Erro ao executar SQL:", erro)
            raise
        finally:
            con.close()

    def executar_query(self, sql, parametros=(), fetchone=False):
        """Executa uma query que retorna resultados (SELECT)"""
        try:
            con = self.conectar()
            cursor = con.cursor()
            cursor.execute(sql, parametros)
            return cursor.fetchone() if fetchone else cursor.fetchall()
        except sqlite3.Error as erro:
            print("Erro ao consultar o banco de dados:", erro)
            raise
        finally:
            con.close()

    def atualizar(self, tabela, id_registro, campos):
        """Atualiza um registro no banco de dados"""
        try:
            con = self.conectar()
            cursor = con.cursor()
            
            sets = ", ".join([f"{k} = ?" for k in campos.keys()])
            valores = list(campos.values()) + [id_registro]
            
            sql = f"UPDATE {tabela} SET {sets} WHERE id = ?"
            cursor.execute(sql, valores)
            con.commit()
            return True
        except sqlite3.Error as erro:
            print(f"Erro ao atualizar {tabela}:", erro)
            raise
        finally:
            con.close()