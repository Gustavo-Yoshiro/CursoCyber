def entrada_validada(mensagem, tipo=str):
    while True:
        valor = input(mensagem).strip()
        if not valor:
            print("Entrada inválida! Tente novamente.")
            continue
        if tipo == int and (not valor.isdigit() or int(valor) < 0):
            print("O ano de publicação deve ser um número válido e positivo!")
            continue
        return tipo(valor)

class Livro:
    def __init__(self, titulo, autor, ano_publicacao, genero):
        self.titulo = titulo
        self.autor = autor
        self.ano_publicacao = int(ano_publicacao)  
        self.genero = genero
        self.disponivel = True
    
    def apresentar(self):
        print(f'Livro: "{self.titulo}", Autor: {self.autor}, Publicado em {self.ano_publicacao}, Gênero: {self.genero}')

class Biblioteca:
    def __init__(self, livros=None):
        self.__livros = livros if livros else []
        self.__livros_emprestados = {}

    def adicionar(self, livro):
        for existente in self.__livros:
            if existente.titulo.lower() == livro.titulo.lower() and existente.autor.lower() == livro.autor.lower():
                print(f'Erro: O livro "{livro.titulo}" do autor "{livro.autor}" já está na biblioteca!')
                return
        
        self.__livros.append(livro)
        print(f'Livro "{livro.titulo}" de {livro.autor} adicionado com sucesso!')

    def listar(self):
        if not self.__livros:
            print("A biblioteca está vazia.")
        else:
            for i, livro in enumerate(self.__livros):
                print(f'{i}: {livro.titulo}')
    
    def remover(self):
        self.listar()
        try:
            n_remover = int(input("Digite o índice do livro que deseja remover: "))
            if 0 <= n_remover < len(self.__livros):
                removido = self.__livros.pop(n_remover)  
                print(f'Livro "{removido.titulo}" removido com sucesso!')
            else:
                print('Índice inválido.')
        except ValueError:
            print("Por favor, insira um número válido.")

    def apresentar_livros(self):  
        if not self.__livros:
            print("A biblioteca está vazia.")
        else:
            for livro in self.__livros:
                livro.apresentar()

    def buscar_livro_titulo(self):
        achou = False
        titulo = input("Digite o titulo do livro: ")
        for existente in self.__livros:
            if existente.titulo.lower() == titulo.lower():
                print(existente)
                achou = True
        if achou != True:
            print("Livro não encontrado!!")

    def emprestar_livro(self):
        if self.listar_nao_emprestados():
            try:
                n_emprestar = int(input('Digite o índice do livro que quer emprestar: '))
                if 0 <= n_emprestar < len(self.__livros) and self.__livros[n_emprestar].disponivel:
                    self.__livros[n_emprestar].disponivel = False
                    nome = input('Digite o nome da pessoa que quer emprestar: ')

                    self.__livros_emprestados[self.__livros[n_emprestar].titulo] = nome
                    print(f'Livro "{self.__livros[n_emprestar].titulo}" emprestado com sucesso para {nome}!')
                else:
                    print("Erro: Índice inválido ou livro já emprestado!")
            except ValueError:
                print("Por favor, insira um número válido.")

    def listar_emprestados(self):
        if not self.__livros_emprestados:
            print("Nenhum livro emprestado no momento.")
        else:
            print("\nLivros emprestados:")
            for titulo, pessoa in self.__livros_emprestados.items():
                print(f'"{titulo}" - Emprestado para {pessoa}')

    def listar_nao_emprestados(self):
        if not self.__livros:
            print("A biblioteca está vazia.")
            return False
        else:
            print("\nLivros disponíveis para empréstimo:")
            disponiveis = False
            for i, livro in enumerate(self.__livros):
                if livro.disponivel:
                    print(f'{i}: "{livro.titulo}" - {livro.autor}')
                    disponiveis = True
            return disponiveis




titulo = entrada_validada("Digite o título do livro: ")
autor = entrada_validada("Digite o nome do autor: ")
ano_publicacao = entrada_validada("Digite o ano de publicação: ", int)
genero = entrada_validada("Digite o gênero do livro: ")
biblioteca1 = Biblioteca()
try:
    livro = Livro(titulo, autor, ano_publicacao, genero)
    biblioteca1.adicionar(livro)
except ValueError as e:
    print(f"Erro ao adicionar o livro: {e}")
titulo = entrada_validada("Digite o título do livro: ")
autor = entrada_validada("Digite o nome do autor: ")
ano_publicacao = entrada_validada("Digite o ano de publicação: ", int)
genero = entrada_validada("Digite o gênero do livro: ")
try:
    livro = Livro(titulo, autor, ano_publicacao, genero)
    biblioteca1.adicionar(livro)
except ValueError as e:
    print(f"Erro ao adicionar o livro: {e}")
biblioteca1.listar()
biblioteca1.apresentar_livros()
biblioteca1.remover()
biblioteca1.listar()
biblioteca1.emprestar_livro()
biblioteca1.listar_emprestados()
biblioteca1.buscar_livro_titulo()
biblioteca1.listar_nao_emprestados()