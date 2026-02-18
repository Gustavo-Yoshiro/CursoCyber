from datetime import datetime, timedelta
import csv
from collections import Counter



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
class ItemBiblioteca:
    def __init__(self,titulo, autor):
        self.titulo = titulo
        self.autor = autor
class Revista(ItemBiblioteca):
    def __init__(self, titulo, autor, edicao_revista):
        super().__init__(titulo, autor)
        self.edicao_revista = edicao_revista
class Livro(ItemBiblioteca):
    def __init__(self, titulo, autor, ano_publicacao, genero, isbn):
        super().__init__(titulo,autor)
        self.ano_publicacao = int(ano_publicacao)  
        self.genero = genero
        self.__disponivel = True
        self.__isbn = isbn
    
    def esta_disponivel(self):
        return self.__disponivel
    
    def isbn(self):
        return self.__isbn
    
    def apresentar(self):
        print(f'Livro: "{self.titulo}", Autor: {self.autor}, Publicado em {self.ano_publicacao}, Gênero: {self.genero}')
    
    def emprestar(self):
        if self.__disponivel:
            self.__disponivel = False
            return True
        else:
            print('Livro não disponivel!')
            return False
    
    def devolver(self):
        self.__disponivel = True

class Usuario:
    id_cont = 1

    def __init__(self, nome):
        self.nome = nome
        self.id = Usuario.id_cont
        Usuario.id_cont += 1
        self.__livros_emprestados = {} 
        self.limite = 3
    
    def pegar_emprestado(self):
        if biblioteca1.tem_nao_emprestados():
            if len(self.__livros_emprestados) == self.limite:
                print('Máximo de livros já emprestados.')
            else:
                livro = biblioteca1.emprestar_livro()
                if livro:
                    data_emprestimo = datetime.now()  
                    self.__livros_emprestados[livro] = data_emprestimo  
                    print(f'Livro "{livro.titulo}" emprestado em {data_emprestimo.strftime("%d/%m/%Y")}')
    
    def devolver(self):
        if not self.__livros_emprestados:
            print("Você não tem livros emprestados.")
            return
        
        print("\nLivros emprestados:")
        for i, (livro, data_emprestimo) in enumerate(self.__livros_emprestados.items()):
            print(f'{i}: {livro.titulo} - Emprestado em {data_emprestimo.strftime("%d/%m/%Y")}')
        
        try:
            n_devolver = int(input("Digite o índice do livro que deseja devolver: "))
            livros_lista = list(self.__livros_emprestados.keys())  
            if 0 <= n_devolver < len(livros_lista):
                livro_a_devolver = livros_lista[n_devolver]  
                self.__livros_emprestados.pop(livro_a_devolver)  
                livro_a_devolver.devolver()  
                print(f'Livro "{livro_a_devolver.titulo}" devolvido com sucesso!')
            else:
                print("Índice inválido.")
        except ValueError:
            print("Por favor, insira um número válido.")
    
    def verificar_atraso(self):
        print("\nLivros emprestados há mais de 14 dias:")
        hoje = datetime.now()
        for livro, data_emprestimo in self.__livros_emprestados.items():
            if hoje - data_emprestimo > timedelta(days=14):
                print(f'{livro.titulo} - Emprestado em {data_emprestimo.strftime("%d/%m/%Y")}')


class Biblioteca:
    def __init__(self):
        self.__livros = []
        self.__usuarios = []
        self.__historico = []

    def registrar_usuario(self, nome):
        usuario = Usuario(nome)  
        self.__usuarios.append(usuario)  
        print(f'Usuário "{nome}" registrado com sucesso!')


    def adicionar(self, livro):
        for existente in self.__livros:
            if existente.isbn() == livro.isbn() :
                print(f'Erro: O livro "{livro.titulo}" do autor "{livro.autor}" já está na biblioteca!')
        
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

    def buscar_livro(self,termo):
        achou = False
        for existente in self.__livros:
            if existente.titulo.lower() == termo.lower() or existente.isbn() == termo or existente == termo:
                existente.apresentar()
                achou = True
        if achou != True:
            print("Livro não encontrado!!")

    def emprestar_livro(self):
        if self.listar_nao_emprestados():
            try:
                n_emprestar = int(input('Digite o índice do livro que quer emprestar: '))
                if 0 <= n_emprestar < len(self.__livros):
                    if self.__livros[n_emprestar].emprestar():
                        print(f'Livro "{self.__livros[n_emprestar].titulo}" emprestado com sucesso!')
                        self.__historico.append(self.__livros[n_emprestar].isbn())
                        return self.__livros[n_emprestar]
            except ValueError:
                print("Por favor, insira um número válido.")

    def listar_nao_emprestados(self):
        encontrou_livro = False  

        print("\nLivros disponíveis para empréstimo:")
        for i, livro in enumerate(self.__livros):  
            if livro.esta_disponivel():
                print(f'{i}: {livro.titulo}')  
                encontrou_livro = True
        
        if not encontrou_livro:  
            print("Nenhum livro disponível para empréstimo.")
            return False
        
        return True
    
    def tem_nao_emprestados(self):
        disponiveis = [livro for livro in self.__livros if livro.esta_disponivel()]
        
        if not disponiveis:
            print("Nenhum livro disponível para empréstimo.")
            return False
        else:
            return True
        
    from collections import Counter

    def gerar_relatorio(self):
        print("\n=== Relatório da Biblioteca ===")

        if self.__historico:
            contagem = Counter(self.__historico)  
            isbn_popular, total_emprestimos = contagem.most_common(1)[0]  

            livro_popular = next((livro for livro in self.__livros if livro.isbn() == isbn_popular), None)

            if livro_popular:
                print(f' Livro mais emprestado: "{livro_popular.titulo}" - {total_emprestimos} vezes')
            else:
                print(f" O livro mais emprestado (ISBN {isbn_popular}) não está mais na biblioteca.")
        else:
            print(" Nenhum empréstimo registrado ainda.")


        hoje = datetime.now()
        usuarios_atrasados = []

        for usuario in self.__usuarios:
            for livro, data_emprestimo in usuario._Usuario__livros_emprestados.items():
                if hoje - data_emprestimo > timedelta(days=14): 
                    usuarios_atrasados.append((usuario.nome, livro.titulo, data_emprestimo.strftime("%d/%m/%Y")))

        if usuarios_atrasados:
            print("\n Usuários com livros atrasados:")
            for nome, livro, data in usuarios_atrasados:
                print(f' - {nome} tem "{livro}" desde {data}')
        else:
            print(" Nenhum usuário com empréstimo atrasado.")

    
    def salvar_dados(self, arquivo="biblioteca.csv"):
        with open(arquivo, mode="w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow(["Título", "Autor", "Ano", "Gênero", "ISBN", "Disponível"])
            for livro in self.__livros:
                writer.writerow([livro.titulo, livro.autor, livro.ano_publicacao, livro.genero, livro.isbn(), livro.esta_disponivel()])
            
            writer.writerow([])
            writer.writerow(["ISBN"])
            for isbn in self.__historico:
                writer.writerow([isbn])
            writer.writerow([])
            writer.writerow(["ID", "Nome", "Livros Emprestados"])
            for usuario in self.__usuarios:
                livros_emprestados = [livro.titulo for livro in usuario._Usuario__livros_emprestados.keys()]
                writer.writerow([usuario.id, usuario.nome, ", ".join(livros_emprestados)])

        print(" Dados da biblioteca e dos usuários salvos com sucesso!")
    def carregar_dados(self, arquivo="biblioteca.csv"):
        try:
            with open(arquivo, mode="r") as file:
                reader = csv.reader(file)
                linhas = list(reader)

                self.__livros.clear()
                self.__historico.clear()
                self.__usuarios.clear()
                

                i = 1
                while i < len(linhas) and linhas[i]:
                    titulo, autor, ano, genero, isbn, disponivel = linhas[i]
                    livro = Livro(titulo, autor, int(ano), genero, isbn)
                    livro._Livro__disponivel = (disponivel == "True")
                    self.__livros.append(livro)
                    i += 1
                i += 2
            
           
                while i < len(linhas) and linhas[i]:
                    isbn = linhas[i][0]  
                    self.__historico.append(isbn)  
                    i += 1


                i += 2  

                while i < len(linhas) and linhas[i]:
                    usuario_id, nome, livros = linhas[i]
                    usuario = Usuario(nome)
                    usuario.id = int(usuario_id) 

                    for titulo in livros.split(", "):
                        for livro in self.__livros:
                            if livro.titulo == titulo:
                                usuario._Usuario__livros_emprestados[livro] = datetime.now()  
                    self.__usuarios.append(usuario)
                    i += 1

            print(" Dados da biblioteca e dos usuários carregados com sucesso!")
        except FileNotFoundError:
            print(" Arquivo não encontrado. Criando nova biblioteca.")


    
            

biblioteca1 = Biblioteca()

# Criando livros
livro1 = Livro("1984", "George Orwell", 1949, "Ficção", "123456789")
livro2 = Livro("Dom Casmurro", "Machado de Assis", 1899, "Romance", "987654321")
livro3 = Livro("O Senhor dos Anéis", "J.R.R. Tolkien", 1954, "Fantasia", "111222333")

# Teste de adição de livros
biblioteca1.adicionar(livro1)
biblioteca1.adicionar(livro2)
biblioteca1.adicionar(livro3)
assert len(biblioteca1._Biblioteca__livros) == 3, "Erro ao adicionar livros"

# Teste de registro de usuário
biblioteca1.registrar_usuario("Alice")
biblioteca1.registrar_usuario("Carlos")
assert len(biblioteca1._Biblioteca__usuarios) == 2, "Erro ao registrar usuários"

# Teste de busca de livro por título ou ISBN
biblioteca1.buscar_livro("1984")  # Deve encontrar o livro
biblioteca1.buscar_livro("123456789")  # Deve encontrar pelo ISBN
biblioteca1.buscar_livro("Livro inexistente")  # Deve imprimir "Livro não encontrado!!"

# Teste de listagem de livros
biblioteca1.listar()

# Teste de apresentação de livros
biblioteca1.apresentar_livros()

# Pegando usuários registrados para os próximos testes
usuario1 = biblioteca1._Biblioteca__usuarios[0]
usuario2 = biblioteca1._Biblioteca__usuarios[1]

# Teste de empréstimo de livro
usuario1.pegar_emprestado()
assert livro1.isbn() in biblioteca1._Biblioteca__historico, "Erro no registro de empréstimo"
assert livro1.isbn() in biblioteca1._Biblioteca__historico, "Erro ao registrar ISBN no histórico"

# Teste de devolução de livro pelo usuário
usuario1.devolver()


# Teste de limite de livros emprestados
usuario1.pegar_emprestado()
usuario1.pegar_emprestado()
usuario1.pegar_emprestado()  
usuario1.pegar_emprestado()# Deve informar que já atingiu o limite
usuario1.verificar_atraso()

# Teste de remoção de livro
biblioteca1.remover()
assert len(biblioteca1._Biblioteca__livros) < 3, "Erro ao remover livro"

# Teste de salvar e carregar dados
biblioteca1.salvar_dados("teste_biblioteca.csv")  # Salvar os dados
biblioteca2 = Biblioteca()  # Criar nova instância para teste
biblioteca2.carregar_dados("teste_biblioteca.csv")  # Carregar dados salvos

assert len(biblioteca2._Biblioteca__livros) == len(biblioteca1._Biblioteca__livros), "Erro ao carregar livros"
assert len(biblioteca2._Biblioteca__usuarios) == len(biblioteca1._Biblioteca__usuarios), "Erro ao carregar usuários"

# Teste de geração de relatório

biblioteca2.apresentar_livros()
biblioteca2.gerar_relatorio()

print("\n✅ Todos os testes passaram com sucesso!")
