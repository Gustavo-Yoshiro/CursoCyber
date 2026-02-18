import json
def adicionar_contato():
    nome = input('Digite o nome do contato: ')
    telefone = input('Digite o telefone: ')
    dicionario = {
        'nome': nome,
        'telefone': telefone,
    }
    try:
        with open("lista_contatos.json", "r") as arquivo:
            dados = json.load(arquivo)
    except FileNotFoundError:
        dados = []

    dados.append(dicionario)

    with open("lista_contatos.json", "w", newline="") as arquivo:
        json.dump(dados, arquivo, indent=4) #isso aqui é sensacional o ident


def listar_contatos():
    try:
        with open("lista_contatos.json", "r") as arquivo:
            lista_contatos = json.load(arquivo)
            for indice, contato in enumerate(lista_contatos, start=1):
                print(f"{indice}. Nome: {contato['nome']} | Telefone: {
                      contato['telefone']}")
    except FileNotFoundError:
        print("O arquivo 'lista_contatos.json' não foi encontrado.")
    except Exception as e:
        print(f"Ocorreu um erro: {e}")

def editar_contato():
    try:
        with open("lista_contatos.json", "r") as arquivo:
            dados = json.load(arquivo)
    except FileNotFoundError:
        print("O arquivo 'lista_contatos.json' não foi encontrado.")
        return

    indice = int(input("Digite o índice do contato que deseja editar: ")) - 1

    if 0 <= indice < len(dados):
        novo_nome = input('Digite o novo nome (ou deixe vazio para manter): ')
        novo_telefone = input(
            'Digite o novo telefone (ou deixe vazio para manter): ')
        if novo_nome:
            dados[indice]['nome'] = novo_nome
        if novo_telefone:
            dados[indice]['telefone'] = novo_telefone

        with open("lista_contatos.json", "w", newline="") as arquivo:
            json.dump(dados, arquivo, indent=4)
        print("Contato atualizado com sucesso.")
    else:
        print("Índice inválido.")


def remover_contato():
    try:
        with open("lista_contatos.json", "r") as arquivo:
            dados = json.load(arquivo)
    except FileNotFoundError:
        print("O arquivo 'lista_contatos.json' não foi encontrado.")
        return

    indice = int(input("Digite o índice do contato que deseja remover: ")) - 1

    if 0 <= indice < len(dados):
        removido = dados.pop(indice)
        with open("lista_contatos.json", "w", newline="") as arquivo:
            json.dump(dados, arquivo, indent=4)
        print(f"Contato '{removido['nome']}' removido com sucesso.")
    else:
        print("Índice inválido.")

def menu():
    while True:
        listar_contatos()
        print("(A)dicionar contato")
        print("(E)ditar contato")
        print("(R)emover contato")
        print("(S)air")

        escolha = input("Escolha uma opção: ").upper()

        if escolha == 'A':
            adicionar_contato()
        elif escolha == 'E':
            editar_contato()
        elif escolha == 'R':
            remover_contato()
        elif escolha == 'S':
            print("Saindo do programa...")
            break
        else:
            print("Opção inválida! Tente novamente.")


menu()
