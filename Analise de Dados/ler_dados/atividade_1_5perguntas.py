import pandas as pd
df = pd.read_csv('Ecommerce_Consumer_Behavior_Analysis_Data.csv')

#quantidade homens e mulheres

generos_count = df['Gender'].value_counts()


solteiros = df[df['Marital_Status'] == 'Single']



impulsivos = df[df['Purchase_Intent']== 'Impulsive']

generos_impulsivos = impulsivos['Gender'].value_counts()

escolaridade_impulsivo = impulsivos['Education_Level'].value_counts()

status_impulsivo = impulsivos['Marital_Status'].value_counts()


# Remove o símbolo '$' e converte para float
df['Purchase_Amount'] = df['Purchase_Amount'].str.replace('$', '').astype(float)

# Agora, você pode aplicar o filtro normalmente
compras_400_mais = df[df['Purchase_Amount'] > 400]

generos_gastadores = compras_400_mais['Gender'].value_counts()
print(generos_gastadores)