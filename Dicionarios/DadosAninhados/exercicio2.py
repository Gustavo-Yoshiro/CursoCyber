produtos = [
    {"nome": "Notebook", "preco": 3000},
    {"nome": "Celular", "preco": 1500},
    {"nome": "Tablet", "preco": 2000}
]
maior = 0
for i in range(len(produtos)):
    if produtos[i]['preco'] > maior:
        maior = produtos[i]['preco']

for i in range (len(produtos)):
    if produtos[i]['preco']==maior:
        print(f"O produto com maior preço é o: {produtos[i]['nome']}")