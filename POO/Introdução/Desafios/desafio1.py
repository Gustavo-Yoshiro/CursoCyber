class Livro:
    def __init__(self,titulo, autor, ano_publicacao, genero):
        self.titulo = titulo
        self.autor = autor
        self.ano_publicacao = ano_publicacao
        self.genero = genero
    
    def apresentar(self):
        print(f'Livro {self.titulo}, do autor {self.autor}, que foi publicado no ano de {self.ano_publicacao}, e que se encaixa no gênero {self.genero}')

class Biblioteca:
    def __init__(self,livros):
        self.livros = livros
    
    def adicionar(self,livro):
        self.livros.append(livro)
    
    def listar(self):
        if not self.livros:
            print("A biblioteca está vazia.")
        else:
            for i, livro in enumerate(self.livros):
                print(f'{i}: {livro.titulo}')  

    def remover(self):
        self.listar()
        n_remover = int(input("Digite o indice que deseja remover: "))
        for i in range(len(self.livros)):
            if i == n_remover:
                del self.livros[i]
                print('Livro removido com sucesso!')
            else:
                print('Livro não encontrado')
    
    def apresentar_livros(self):  
        if not self.livros:
            print("A biblioteca está vazia.")
        else:
            for livro in self.livros:
                livro.apresentar() 
    
biblioteca1 = Biblioteca([])
titulo = input("Digite o título do livro: ")
autor = input("Digite o nome do autor: ")
ano_publicacao = input("Digite o ano de publicação: ")
genero = input("Digite o gênero do livro: ")
livro = Livro(titulo, autor, ano_publicacao, genero)
biblioteca1.adicionar(livro)
biblioteca1.listar()
biblioteca1.apresentar_livros()
biblioteca1.remover()
biblioteca1.listar()
