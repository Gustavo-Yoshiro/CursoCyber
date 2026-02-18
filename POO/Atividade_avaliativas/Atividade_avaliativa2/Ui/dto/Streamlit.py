import streamlit as st

st.title("Gerenciador de Pagamentos ")

metodo_pagamento = st.selectbox(
    "Escolha o método de pagamento:",
    ["Cartão de Crédito", "PayPal", "Transferência Bancária"]
)

aba_cartao, aba_paypal, aba_transferencia = st.tabs(["Cartão de Crédito", "PayPal", "Transferência Bancária"])

if metodo_pagamento == "Cartão de Crédito":
    with aba_cartao:
        st.header("Pagamento via Cartão de Crédito")
        numero_cartao = st.text_input("Número do Cartão")
        cvv = st.text_input("CVV")
        validade = st.date_input("Data de validade")

        st.button("Confirmar Pagamento")

elif metodo_pagamento == "PayPal":
    with aba_paypal:
        st.header("Pagamento via PayPal")
        email_paypal = st.text_input("E-mail do PayPal")
        senha_paypal = st.text_input("Senha", type="password")
        st.button("Conectar ao PayPal")

elif metodo_pagamento == "Transferência Bancária":
    with aba_transferencia:
        st.header("Transferência Bancária")
        banco = st.selectbox("Escolha o banco:", ["Banco A", "Banco B", "Banco C"])
        conta = st.text_input("Número da Conta")
        agencia = st.text_input("Agência")
        st.button("Realizar Transferência")