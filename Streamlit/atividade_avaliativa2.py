import sqlite3
import streamlit as st
from datetime import date, datetime
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd


def adapt_date(date_obj):
    return date_obj.strftime("%Y-%m-%d") 

def convert_date(date_text):
    if isinstance(date_text, bytes):
        date_text = date_text.decode("utf-8") 
    return datetime.strptime(date_text, "%Y-%m-%d").date()

sqlite3.register_adapter(date, adapt_date)
sqlite3.register_converter("DATE", convert_date)

def conectar_banco():
    conn = sqlite3.connect("meu_banco_de_dados.db", detect_types=sqlite3.PARSE_DECLTYPES)
    return conn


def validar_login(usuario, senha):
    conn = conectar_banco()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT id FROM usuarios
    WHERE nome = ? AND senha = ?
    """, (usuario, senha))
    resultado = cursor.fetchone()  # Retorna o ID do usuário
    conn.close()
    return resultado

def registrar_usuario(nome, idade, email, senha):
    conn = conectar_banco()
    cursor = conn.cursor()
    try:
        # Inserir novo usuário
        cursor.execute("""
        INSERT INTO usuarios (nome, idade, email, senha)
        VALUES (?, ?, ?, ?)
        """, (nome, idade, email, senha))
        conn.commit()
        
        # Obter o ID do novo usuário
        novo_usuario_id = cursor.lastrowid

        # Criar registro inicial na tabela banco
        cursor.execute("""
        INSERT INTO banco (usuario_id, saldo, receitas, despesas)
        VALUES (?, ?, ?, ?)
        """, (novo_usuario_id, 0.0, 0.0, 0.0))
        conn.commit()

        st.success("Usuário registrado com sucesso! Faça login para acessar.")
    except sqlite3.IntegrityError:
        st.error("Erro: Este email já está em uso!")
    finally:
        conn.close()

def adicionar_transacao(tipo, valor, categoria, usuario_id):
    conn = conectar_banco()
    cursor = conn.cursor()
    
    data_hoje = date.today()

    if tipo == "receita":
        cursor.execute("""
        UPDATE banco
        SET saldo = saldo + ?, receitas = receitas + ?
        WHERE usuario_id = ?
        """, (valor, valor, usuario_id))

    elif tipo == "despesa":
        cursor.execute("""
        UPDATE banco
        SET saldo = saldo - ?, despesas = despesas + ?
        WHERE usuario_id = ?
        """, (valor, valor, usuario_id))

    cursor.execute("""
    INSERT INTO historico (tipo, valor, data, categoria, usuario_id)
    VALUES (?, ?, ?, ?, ?)
    """, (tipo, valor, data_hoje, categoria, usuario_id))

    conn.commit()
    conn.close()

def obter_relatorio_filtrado(usuario_id, tipo=None, categoria=None, data_inicio=None, data_fim=None):
    conn = conectar_banco()
    cursor = conn.cursor()

    query = """
    SELECT data, tipo, valor, categoria
    FROM historico
    WHERE usuario_id = ?
    """
    params = [usuario_id]

    if tipo:
        query += " AND tipo = ?"
        params.append(tipo)

    if categoria:
        query += " AND categoria = ?"
        params.append(categoria)

    if data_inicio:
        query += " AND data >= ?"
        params.append(data_inicio)

    if data_fim:
        query += " AND data <= ?"
        params.append(data_fim)

    query += " ORDER BY data DESC"

    cursor.execute(query, tuple(params))
    relatorio = cursor.fetchall()
    conn.close()
    return relatorio

def obter_saldo_e_historico(usuario_id):
    conn = conectar_banco()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT saldo, receitas, despesas
    FROM banco
    WHERE usuario_id = ?
    """, (usuario_id,))
    resultado = cursor.fetchone()
    if resultado:
        saldo, receitas, despesas = resultado
    else:
        saldo, receitas, despesas = 0.0, 0.0, 0.0  

    # Obter últimas 5 transações 
    cursor.execute("""
    SELECT tipo, valor, data, categoria
    FROM historico
    WHERE usuario_id = ?
    ORDER BY data DESC
    LIMIT 5
    """, (usuario_id,))
    historico = cursor.fetchall()

    conn.close()
    return saldo, receitas, despesas, historico

def obter_dia_mais_gasto(usuario_id):
    conn = conectar_banco()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT strftime('%w', data) AS dia_semana, SUM(valor) AS total_gasto
    FROM historico
    WHERE usuario_id = ? AND tipo = 'despesa'
    GROUP BY dia_semana
    ORDER BY total_gasto DESC
    LIMIT 1
    """, (usuario_id,))
    resultado = cursor.fetchone()
    conn.close()
    dias_semana = ["Domingo", "Segunda-feira", "Terça-feira", "Quarta-feira", "Quinta-feira", "Sexta-feira", "Sábado"]
    return dias_semana[int(resultado[0])] if resultado else "Nenhum gasto registrado"

def obter_media_gastos(usuario_id):
    conn = conectar_banco()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT AVG(valor) FROM historico
    WHERE usuario_id = ? AND tipo = 'despesa'
    """, (usuario_id,))
    resultado = cursor.fetchone()
    conn.close()
    return resultado[0] if resultado else 0.0

def obter_categoria_mais_gasta(usuario_id):
    conn = conectar_banco()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT categoria, SUM(valor) AS total_gasto
    FROM historico
    WHERE usuario_id = ? AND tipo = 'despesa'
    GROUP BY categoria
    ORDER BY total_gasto DESC
    LIMIT 1
    """, (usuario_id,))
    resultado = cursor.fetchone()
    conn.close()
    return resultado[0] if resultado else "Nenhuma categoria registrada"

def obter_dados_historico(usuario_id):
    conn = conectar_banco()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT data, valor FROM historico
    WHERE usuario_id = ? AND tipo = 'despesa'
    ORDER BY data
    """, (usuario_id,))
    dados = cursor.fetchall()
    conn.close()
    return pd.DataFrame(dados, columns=["Data", "Valor"])

def obter_dados_por_categoria(usuario_id):
    conn = conectar_banco()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT categoria, SUM(valor) AS total_gasto
    FROM historico
    WHERE usuario_id = ? AND tipo = 'despesa'
    GROUP BY categoria
    """, (usuario_id,))
    dados = cursor.fetchall()
    conn.close()
    return pd.DataFrame(dados, columns=["Categoria", "Valor"])


def exibir_graficos(usuario_id):
    df_historico = obter_dados_historico(usuario_id)
    df_categorias = obter_dados_por_categoria(usuario_id)

    if not df_historico.empty:
        st.subheader("Despesas ao longo do tempo")
        fig, ax = plt.subplots(figsize=(8, 4))
        sns.lineplot(x="Data", y="Valor", data=df_historico, marker="o", ax=ax)
        ax.set_title("Evolução dos Gastos")
        ax.set_xlabel("Data")
        ax.set_ylabel("Valor (R$)")
        st.pyplot(fig)

    if not df_categorias.empty:
        st.subheader("Distribuição de despesas por categoria")
        fig, ax = plt.subplots(figsize=(8, 4))
        sns.barplot(x="Categoria", y="Valor", hue="Categoria", data=df_categorias, palette="Blues", legend=False, ax=ax)
        ax.set_title("Gastos por Categoria")
        ax.set_xlabel("Categoria")
        ax.set_ylabel("Valor Total (R$)")
        st.pyplot(fig)

# Configuração da página
st.set_page_config(page_title="Money Safe", layout="wide")

# Verificar login
if "logado" not in st.session_state:
    st.session_state.logado = False

if not st.session_state.logado:
    st.title("Bem-vindo!")

    tabs = st.tabs(["Login", "Registrar"])

    # Login
    with tabs[0]:
        st.subheader("Login")
        usuario_input = st.text_input("Usuário")
        senha_input = st.text_input("Senha", type="password")
        
        if st.button("Entrar"):
            usuario = validar_login(usuario_input, senha_input)
            if usuario:
                st.session_state.logado = True
                st.session_state.usuario = usuario_input
                st.session_state.usuario_id = usuario[0]  # Armazena o ID do usuário
            else:
                st.error("Usuário não encontrado ou senha incorreta!")

    # Registrar
    with tabs[1]:
        st.subheader("Registrar-se")
        with st.form("registro"):
            nome = st.text_input("Nome completo")
            idade = st.number_input("Idade", min_value=0, max_value=150, step=1)
            email = st.text_input("Email")
            senha = st.text_input("Senha", type="password")
            senha_confirmacao = st.text_input("Confirme sua senha", type="password")
            registrado = st.form_submit_button("Registrar")

            if registrado:
                if senha != senha_confirmacao:
                    st.error("As senhas não coincidem!")
                else:
                    registrar_usuario(nome, idade, email, senha)
else:
    st.title(f"Bem-vindo, {st.session_state.usuario}!")
    st.write("Você está autenticado no sistema.")

    tabs = st.tabs(["Receita e Despesa", "Saldo", "Relatório"])

    # Receita e Despesa
    with tabs[0]:
        st.subheader("Adicionar Receita ou Despesa")
        
        tipo = st.selectbox("Tipo de Transação", ["receita", "despesa"])
        valor = st.number_input("Valor", min_value=0.0, step=0.01)
        
        categoria = None
        if tipo == "despesa":
            categoria = st.selectbox("Categoria", ["Saúde", "Alimentação", "Lazer", "Transporte", "Outros"])
        else:
            categoria = "Receita"  # Correção: Define uma categoria padrão para receitas
        
        if st.button("Adicionar"):
            if "transacao_em_processamento" not in st.session_state:
                st.session_state["transacao_em_processamento"] = True  # Bloqueia transações adicionais
                adicionar_transacao(tipo, valor, categoria, st.session_state.usuario_id)
                st.success(f"{tipo.capitalize()} de R${valor:.2f} adicionada com sucesso!")
                del st.session_state["transacao_em_processamento"]  # Libera após o término

    # Saldo
    with tabs[1]:
        st.subheader("Saldo e Últimas Transações")

        saldo, receitas, despesas, historico = obter_saldo_e_historico(st.session_state.usuario_id)
        st.metric("Saldo Atual", f"R${saldo:.2f}")
        st.write(f"**Total Receitas**: R${receitas:.2f} | **Total Despesas**: R${despesas:.2f}")
        
        st.write("### Últimas Transações:")
        if historico:
            for transacao in historico:
                if transacao[0] == "despesa":
                    st.write(f"- Tipo: {transacao[0].capitalize()}, Valor: R${transacao[1]:.2f}, Categoria: {transacao[3]}, Data: {transacao[2]}")
                else:
                    st.write(f"- Tipo: {transacao[0].capitalize()}, Valor: R${transacao[1]:.2f}, Data: {transacao[2]}")
        else:
            st.write("Nenhuma transação registrada até o momento.")
    #relatório
    with tabs[2]:
        st.subheader("Relatório Personalizado e Dashboard Financeiro")

        usuario_id = st.session_state.usuario_id
        dia_mais_gasto = obter_dia_mais_gasto(usuario_id)
        media_gastos = obter_media_gastos(usuario_id)
        categoria_mais_gasta = obter_categoria_mais_gasta(usuario_id)

        col1, col2, col3 = st.columns(3)
        col1.metric(label="Dia da Semana com Maior Gasto", value=dia_mais_gasto)
        if media_gastos is not None:
            col2.metric(label="Média de Gastos Diários", value=f"R${media_gastos:.2f}")
        else:
            col2.metric(label="Média de Gastos Diários", value="Valor não disponível")
        col3.metric(label="Categoria Mais Gasta", value=categoria_mais_gasta)

        exibir_graficos(usuario_id)

        tipo = st.selectbox("Tipo de Transação", ["Todos", "receita", "despesa"])
        tipo = None if tipo == "Todos" else tipo  

        categoria = st.selectbox("Categoria", ["Todas", "Saúde", "Alimentação", "Lazer", "Transporte", "Outros"])
        categoria = None if categoria == "Todas" else categoria  

        data_inicio = st.date_input("Data de Início", value=None)
        data_fim = st.date_input("Data de Fim", value=None)

        if st.button("Filtrar Relatório"):
            relatorio = obter_relatorio_filtrado(
                st.session_state.usuario_id,
                tipo=tipo,
                categoria=categoria,
                data_inicio=data_inicio if data_inicio else None,
                data_fim=data_fim if data_fim else None,
            )

            if relatorio:
                st.write("### Resultados do Relatório:")
                for linha in relatorio:
                    st.write(f"- Data: {linha[0]}, Tipo: {linha[1].capitalize()}, Valor: R${linha[2]:.2f}, Categoria: {linha[3]}")
            else:
                st.write("Nenhuma transação encontrada com os filtros aplicados.")


    if st.button("Sair"):
        st.session_state.logado = False
        st.experimental_rerun()
