import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv("Ecommerce_Consumer_Behavior_Analysis_Data.csv")

st.title(" Dashboard - Análise de Comportamento do Consumidor")

opcao = st.sidebar.selectbox("Escolha uma análise:", [
    "Visão Geral",
    "Distribuição por Gênero",
    "Quantidade de solteiros",
    "Categoria de produto mais comprada",
    "Valor médio gasto por compra",
    "Método de pagamento mais usado",
    "Comparação: Online vs. Loja Física",
    "Avaliação média dos produtos",
    "Valor médio de compra por gênero",
    "Valor médio de compra por estado civil"
])

if opcao == "Visão Geral":
    st.subheader(" Público-alvo")
    st.write(f"Idade média dos clientes: **{df['Age'].mean():.2f} anos**")
    st.write("Proporção de clientes por nível de renda:")
    st.bar_chart(df["Income_Level"].value_counts())

elif opcao == "Distribuição por Gênero":
    st.subheader(" Distribuição por Gênero")
    fig = px.pie(df, names="Gender", title="Porcentagem de cada gênero", hole=0.4)
    st.plotly_chart(fig)

elif opcao == "Quantidade de solteiros":
    solteiros = df[df["Marital_Status"] == "Single"].shape[0]
    st.subheader(" Quantidade de solteiros")
    st.write(f"Total de clientes solteiros: **{solteiros}**")

elif opcao == "Categoria de produto mais comprada":
    categoria_mais_comprada = df["Purchase_Category"].value_counts().idxmax()
    st.subheader(" Categoria mais comprada")
    st.write(f"A categoria de produto mais comprada é **{categoria_mais_comprada}**.")

elif opcao == "Valor médio gasto por compra":
    df["Purchase_Amount"] = df["Purchase_Amount"].str.replace("$", "").astype(float)
    valor_medio_compra = df["Purchase_Amount"].mean()
    st.subheader(" Valor médio gasto por compra")
    st.write(f"Os clientes gastam, em média, **${valor_medio_compra:.2f}** por compra.")

elif opcao == "Método de pagamento mais usado":
    metodo_pagamento = df["Payment_Method"].value_counts().idxmax()
    st.subheader(" Método de pagamento mais usado")
    st.write(f"O método de pagamento mais usado é **{metodo_pagamento}**.")

elif opcao == "Comparação: Online vs. Loja Física":
    st.subheader(" Online vs. Loja Física")
    fig = px.bar(df, x="Purchase_Channel", title="Quantidade de compras online vs. loja física")
    st.plotly_chart(fig)

elif opcao == "Avaliação média dos produtos":
    st.subheader(" Avaliação média dos produtos")
    st.write(f"A média de avaliação dos produtos é **{df['Product_Rating'].mean():.2f} estrelas**.")

elif opcao == "Valor médio de compra por gênero":
    fig = px.bar(df.groupby("Gender")["Purchase_Amount"].mean().reset_index(), x="Gender", y="Purchase_Amount", title="Valor médio de compra por gênero")
    st.plotly_chart(fig)

elif opcao == "Valor médio de compra por estado civil":
    fig = px.bar(df.groupby("Marital_Status")["Purchase_Amount"].mean().reset_index(), x="Marital_Status", y="Purchase_Amount", title="Valor médio de compra por estado civil")
    st.plotly_chart(fig)

st.write("Para rodar o dashboard, execute este comando no terminal:")
st.code("streamlit run dashboard.py")