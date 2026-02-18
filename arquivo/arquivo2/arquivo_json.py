import json
dicionario = {"nome": "Maria", "idade":
 25}
with open('dados.json','w') as arquivo:
    json.dump(dicionario,arquivo)
    