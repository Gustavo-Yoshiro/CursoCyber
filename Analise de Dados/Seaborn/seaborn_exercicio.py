import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# Carregar o dataset
dados = pd.read_csv("Ecommerce_Consumer_Behavior_Analysis_Data.csv")

# Exercicio 1
sns.histplot(data=dados, x="Age", kde=True)
plt.savefig('Exercicio1.png')
plt.close()

# Exercicio 2
sns.set_theme(style="darkgrid", palette="pastel")
sns.countplot(data=dados, x="Gender")
plt.savefig('Exercicio2.png')
plt.close()

# Exercicio 3
sns.boxplot(data=dados, x="Income_Level", y="Purchase_Amount")
plt.savefig('Exercicio3.png')
plt.close()

# Exercicio 4
sns.histplot(data=dados, x="Customer_Satisfaction", kde=True, hue="Gender")
plt.savefig('Exercicio4.png')
plt.close()

# Exercicio 5
sns.scatterplot(data=dados, x="Time_Spent_on_Product_Research(hours)", y="Product_Rating", hue="Purchase_Category")
plt.savefig('Exercicio5.png')
plt.close()

# Exercicio 6
sns.violinplot(data=dados, x="Brand_Loyalty", y="Purchase_Channel", hue="Discount_Used")
plt.savefig('Exercicio6.png')
plt.close()

# Exercicio 7
sns.barplot(data=dados, x="Customer_Loyalty_Program_Member", y="Frequency_of_Purchase")
plt.savefig('Exercicio7.png')
plt.close()

# Exercicio 8
cross_tab = dados.pivot_table(index="Payment_Method", columns="Device_Used_for_Shopping", aggfunc="size", fill_value=0)
sns.heatmap(cross_tab, annot=True, fmt="d", cmap="Blues")
plt.savefig('Exercicio8.png')
plt.close()


dados["Purchase_Amount"] = dados["Purchase_Amount"].str.replace('$', '', regex=False).str.strip()
dados["Purchase_Amount"] = pd.to_numeric(dados["Purchase_Amount"], errors='coerce')

# Exercicio 9
# Filtrar para as 10 principais localizações
categorias = dados["Location"].value_counts().index[:10]
dados_filtrados = dados[dados["Location"].isin(categorias)]

g = sns.FacetGrid(dados_filtrados, col="Location", col_wrap=4, height=4)
g.map(sns.scatterplot, "Age", "Purchase_Amount")
g.add_legend()

plt.savefig('Exercicio9_otimizado.png')
plt.close()

# Exercicio 10
# Converter a coluna 'Time_of_Purchase' para datetime
dados["Time_of_Purchase"] = pd.to_datetime(dados["Time_of_Purchase"])
dados["Mes_Ano"] = dados["Time_of_Purchase"].dt.to_period("M")

# Calcular a média mensal de 'Purchase_Amount'
media_mensal = dados.groupby("Mes_Ano")["Purchase_Amount"].mean().reset_index()
media_mensal["Mes_Ano"] = media_mensal["Mes_Ano"].dt.to_timestamp()

sns.lineplot(data=media_mensal, x="Mes_Ano", y="Purchase_Amount")
plt.savefig('Exercicio10.png')
plt.close()

# Exercicio 11

#tive que pedir ajuda pois nao estava funcionando
# Verificar e garantir que a coluna Shipping_Preference está correta
dados["Shipping_Preference"] = dados["Shipping_Preference"].fillna("Unknown")
dados["Shipping_Preference"] = dados["Shipping_Preference"].astype('category')

# Selecionar variáveis numéricas e adicionar Shipping_Preference
variaveis_numericas = dados.select_dtypes(include=['float64', 'int64']).copy()
variaveis_numericas["Shipping_Preference"] = dados["Shipping_Preference"]

# Criar o pairplot
sns.pairplot(variaveis_numericas, hue="Shipping_Preference", diag_kind="kde")
plt.savefig('Exercicio11.png')
plt.close()