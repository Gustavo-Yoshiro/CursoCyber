import sqlite3

conn = sqlite3.connect("meu_banco_de_dados.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    idade INTEGER,
    email TEXT UNIQUE,
    senha TEXT NOT NULL
)
""")
cursor.execute("""
CREATE TABLE IF NOT EXISTS banco (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    saldo FLOAT,
    receitas FLOAT,
    despesas FLOAT,
    usuario_id INTEGER,
    FOREIGN KEY (usuario_id) REFERENCES usuarios (id)
)
""")

# Criando a tabela de histórico
cursor.execute("""
CREATE TABLE IF NOT EXISTS historico (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tipo TEXT NOT NULL,  -- "receita" ou "despesa"
    valor FLOAT NOT NULL,
    data DATE NOT NULL,
    categoria TEXT,       -- Nova coluna para categorias
    usuario_id INTEGER,
    FOREIGN KEY (usuario_id) REFERENCES usuarios (id)
)
""")

# Confirmando as mudanças
conn.commit()
conn.close()
