import pandas as pd
df = pd.read_csv('vgsales.csv')

#1 Quantas linhas e colunas existem no dataset? 
linhas_colunas = df.shape
print(f'Existem isso de linhas e colunas :{linhas_colunas}')
print("*"*140)

#2 Qual é o total de vendas globais (Global_Sales) somando todas as linhas?  
soma_global = df['Global_Sales'].sum()
print(f'O total de vendas globais totaliza em {soma_global}')
print("*"*140)

#3 Liste os 10 primeiros jogos do ranking.  
dez_primeiros = df.head(10)
dez_primeiros.index = range(1, 11)  

print(f'Esses são os dez primeiros jogos: \n {dez_primeiros["Name"]}')
print("*"*140)

#4 Quantos jogos foram lançados no ano de 2006?  
jogos_de_2006 = df[df["Year"]== 2006]
quantidade_jogos_2006 = jogos_de_2006.shape[0]
print(f'Essa é a quantidade de jogos que foram lançados em 2006: \n {quantidade_jogos_2006}')
print("*"*140)

#5 Mostre todos os jogos publicados pela "Nintendo" com vendas europeias (EU_Sales) acima de 10 milhões.  
jogos_nintendo_mais_10m = df[(df['Publisher'] == 'Nintendo') & (df['EU_Sales'] > 10)]

print(f'Esses são os jogos da nintendo com maid de 10 milhões de vendas na Europa: \n {jogos_nintendo_mais_10m['Name']}')
print("*"*140)

#6 Quais jogos do gênero "Racing" estão presentes no dataset?  
jogos_de_corrida = df[df["Genre"] == "Racing"]
print(f'Esses são os jogos de corrida que aparecem: \n {jogos_de_corrida['Name']}')
print("*"*140)

#7 Qual é a média de vendas na América do Norte (NA_Sales) para todos os jogos?  
media_na_jogos = df['NA_Sales'].mean()
print(f'Essa é a media do NA para todos os jogos : \n{media_na_jogos}')
print("*"*140)

#8 Qual editora (Publisher) aparece mais vezes no dataset?  
editoras = df['Publisher'].value_counts()
maior_editora = editoras.idxmax()
print(f'A editora que mais apareceu foi a(o): \n {maior_editora}')
print("*"*140)

#9 Quantos gêneros diferentes (Genre) existem na base de dados?  
generos_count = df['Genre'].value_counts()
quantidade_generos = generos_count.shape[0]
print(f'Existem essa quantidade de generos: \n {quantidade_generos}')
print("*"*140)

#10 Quais são os 5 jogos com maiores vendas no Japão (JP_Sales)?  
cinco_maiores_jogos_JP = df.nlargest(5, 'JP_Sales')
print(f'Esses são os 5 jogos mais vendidos no Japão: \n{cinco_maiores_jogos_JP["Name"]}')
print("*"*140)

#11 Ordene o dataset por ano de lançamento em ordem decrescente.  
jogos_ano_lançamento_decrescente = df.sort_values(by='Year', ascending=False)
print(f'Jogos ordenados em ano de lançamento decrescente:\n{jogos_ano_lançamento_decrescente['Name']}')
print("*"*140)

#12 Qual jogo tem a maior diferença entre vendas norte-americanas (NA_Sales) e japonesas (JP_Sales)?  ]
diferencas= abs(df['NA_Sales'] - df['JP_Sales'])

jogo_maior_diferenca = df.loc[diferencas.idxmax()]

print(f'O jogo com a maior diferença entre vendas norte-americanas e japonesas é: {jogo_maior_diferenca["Name"]}')
print("*"*140)

#13 Qual gênero tem o maior total de vendas globais?  
vendas_genero = df.groupby("Genre")["Global_Sales"].sum()

top_genre = vendas_genero.idxmax()
top_sales = vendas_genero.max()

print(f"O gênero com o maior total de vendas globais é '{top_genre}' com {top_sales:.2f} milhões de unidades.")
print("*"*140)

#14 Existem valores faltantes (NaN) na coluna "Year"? Quantos?  
valores_faltantes = df["Year"].isna().sum()
print(f"Existem {valores_faltantes} valores faltantes na coluna 'Year'.")
print("*"*140)

#15 Quantos jogos venderam mais de 30 milhões globalmente (Global_Sales)?  
jogos_mais_30m = df[(df['Global_Sales'] > 30)]
print(jogos_mais_30m)
print("*"*140)

#16 Qual a posição no ranking (Rank) do jogo "Mario Kart Wii"?  
mario_kart_rank = df.loc[df["Name"] == "Mario Kart Wii", "Rank"].values
print(f"A posição no ranking do jogo 'Mario Kart Wii' é: {mario_kart_rank[0]}")
print("*"*140)

#17 Quais são os dados completos do jogo que está na terceira posição do ranking? 
terceiro_rank = df[df["Rank"] == 3].values
print(terceiro_rank)
print("*"*140)

#18 Crie uma nova coluna "Total_Regional" somando NA_Sales + EU_Sales + JP_Sales + Other_Sales  
df["Total_Regional"] = df["NA_Sales"] + df["EU_Sales"] + df["JP_Sales"] + df["Other_Sales"]
print(df.head())
print("*"*140)

#19 Qual a diferença percentual entre Global_Sales e Total_Regional para o primeiro jogo da lista?  
#Apenas olhando a não há diferenças entre o Total_Regional e o Globlal_Sales

#Desafios:  
#20 Encontre o jogo com vendas "Other_Sales" mais próximas da média dessa coluna.  
media_outras_vendas = df["Other_Sales"].mean()
jogo_mais_proximo = df.iloc[(df["Other_Sales"] - media_outras_vendas).abs().idxmin()]

print(f"O jogo com vendas 'Other_Sales' mais próximas da média ({media_outras_vendas:.2f}) é:")
print(jogo_mais_proximo[["Name", "Other_Sales"]])
print("*"*140)

#21. Qual jogo possui vendas na América do Norte (NA_Sales) maiores do que as vendas na Europa (EU_Sales) e no Japão (JP_Sales) combinadas?
jogos_na_sales = df[df["NA_Sales"] > (df["EU_Sales"] + df["JP_Sales"])]

print("Jogos com vendas na América do Norte maiores que Europa e Japão combinados:")
print(jogos_na_sales[["Name", "NA_Sales", "EU_Sales", "JP_Sales"]])
print("*"*140)

#22 Qual editora (Publisher) tem a maior média de vendas globais por jogo (Global_Sales)?  
editora_global_sales = df.groupby("Publisher")["Global_Sales"].mean()
primeira_editora = editora_global_sales.idxmax()
primeira_editora_avg = editora_global_sales.max()

print(f"A editora com a maior média de vendas globais por jogo é: {primeira_editora}, com uma média de {primeira_editora_avg:.2f} milhões.")
print("*"*140)

#23 Qual jogo tem a maior porcentagem de vendas no Japão (JP_Sales) em relação às vendas globais (Global_Sales)?  
df["JP_Percentage"] = (df["JP_Sales"] / df["Global_Sales"]) * 100

top_jp_percentagem = df.loc[df["JP_Percentage"].idxmax()]

print(f"O jogo com maior porcentagem de vendas no Japão em relação ao global é:")
print(top_jp_percentagem[["Name", "JP_Percentage"]])
print("*"*140)

#24 Quantos jogos foram lançados pela mesma Publisher em pelo menos 3 plataformas (Platform) diferentes? 

editora_platform_count = df.groupby("Publisher")["Platform"].nunique()
editoras_com_3_platforms = editora_platform_count[editora_platform_count >= 3]

print(f"Número de jogos lançados por Publishers em pelo menos 3 plataformas diferentes:")
print(len(editoras_com_3_platforms)) 
print("*"*140)

#25 Qual é o jogo mais antigo (Year) no dataset que ainda possui vendas globais (Global_Sales) acima de 20 milhões?

jogos_mais_20 = df[df["Global_Sales"] > 20]
jogo_mais_velho = jogos_mais_20.loc[jogos_mais_20["Year"].idxmin()]

print(f"O jogo mais antigo no dataset com vendas globais acima de 20 milhões é:")
print(jogo_mais_velho[["Name", "Year", "Global_Sales"]])
