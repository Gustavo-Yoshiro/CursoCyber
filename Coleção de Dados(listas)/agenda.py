contatos = []
def adicionar_contato(nome,telefone):
    contatos.append(f"{nome}: {telefone}")
def buscar_contato(nome,telefone):
    for contato in contatos:
        dividido = contato.split(':')
        if dividido

escolha = -1
while escolha != 0:
    print('1. Adicionar contatos\n 2. Buscar contato(nome/telefone \n 3. Organizar grupos \n 0. Sair)')