class ListaDeCompras:
    def __init__(self, itens=None):
        self.__itens = itens if itens else []  
    
    def adicionar_itens(self, item):
        if not item:  
            print('Por favor, não adicione um item vazio!')
        elif isinstance(item, list):  
            for i in item:
                self.adicionar_itens(i)
        elif item in self.__itens:
            print('Item já adicionado!')
        else:
            self.__itens.append(item)

    def listar(self):
        if not self.__itens:
            print("Não há itens.")
        else:
            for i, item in enumerate(self.__itens):
                print(f'{i}: {item}')

    def remover(self):
        self.listar()
        try:
            n_remover = int(input("Digite o índice que deseja remover: "))
            if 0 <= n_remover < len(self.__itens):
                self.__itens.pop(n_remover)  # Usa pop() para evitar erro de loop
                print('Item removido com sucesso!')
            else:
                print('Índice inválido.')
        except ValueError:
            print("Por favor, insira um número válido.")


lista = ListaDeCompras(['Banana'])
lista.listar()
lista.adicionar_itens('')
lista.adicionar_itens('Maçã')
lista.adicionar_itens('Pera')
lista.adicionar_itens('Maçã')
lista.remover()
lista.listar()
lista.adicionar_itens(['Canana', 'Xarope'])  
lista.listar()