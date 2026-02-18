import pandas as pd
df = pd.read_csv('Ecommerce_Consumer_Behavior_Analysis_Data.csv')

# Qual é o público alvo?
generos_count = df['Gender'].value_counts().head(2)

estado_civil = df['Marital_Status'].value_counts().head(2)

idades = df['Age'].value_counts().head(2)

print(f"O publico alvo são normalmente: {generos_count}, {estado_civil}, {idades}")

# quantidade de cada gênero

print(df['Gender'].value_counts())

# porcentagem de cada gênero

print(df['Gender'].value_counts(normalize=True) * 100)

# Quantos solteiros tem?
solteiros = df[df['Marital_Status'] == 'Single']
quantidade_solteiros = solteiros.shape[0]
print(f'A quantidade de solteiros é de : {quantidade_solteiros}')

# Qual é a idade média dos clientes?

print(f'Idade média dos clientes: {df["Age"].mean()}')

# Qual é a idade média por nível de renda?
idade_media_por_renda = df.groupby('Income_Level')['Age'].mean()

print(idade_media_por_renda)

# Qual é a idade média por gênero?
idade_media_por_genero = df.groupby('Gender')['Age'].mean()
print(f'Idade media por genero: {idade_media_por_genero}')

# Qual é a proporção de clientes por nível de renda (Baixa, Média, Alta)?
print('A proporção em porcentagem é de : ' + str(df['Income_Level'].value_counts(normalize=True) * 100))

# Qual é a categoria de produto mais comprada?
categoria = df['Purchase_Category'].value_counts()
maior_categoria = categoria.idxmax()
print(f'A categoria de produto mais compradad é a: { maior_categoria}')

# Qual é o valor médio gasto por compra?
valor_compra = df['Purchase_Amount'].str.replace('$', '').astype(float)
print(f'O valor médio gasto por compras é de : {valor_compra.mean():.2f}')

# Qual é o método de pagamento mais usado?
metodos_pagamento = df['Payment_Method'].value_counts()
print(f"O método de pagamento mais utilizado é o {metodos_pagamento.idxmax()}")

# Quantas compras foram feitas online vs. em loja física?
forma = df['Purchase_Channel'].value_counts()
print(f"Essa é a quantidade de compras feitas onlie e fisicamente: \n {forma}")
# Qual é a avaliação média dos produtos?

print(f'A avaliação média dos produtos : \n {df['Product_Rating'].mean()}')
# O valor médio de compra é maior para clientes do gênero feminino ou masculino?

df['Purchase_Amount'] = df['Purchase_Amount'].str.replace('$', '', regex=False).astype(float)
medias = df.groupby('Gender')['Purchase_Amount'].mean()
print(medias)

# O valor médio de compra pelo marital status

outras_medias = df.groupby('Marital_Status')['Purchase_Amount'].mean()
print(outras_medias)