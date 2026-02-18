from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QWidget

class CadastroProdutos(QWidget):
    def __init__(self):
        super().__init__()
        uic.loadUi("Qt designer/Exemplo/exemplo3.ui", self)  
        
        self.lista_produtos = []  
        self.salvarButton.clicked.connect(self.salvar_produto)  

    def salvar_produto(self):
        nome = self.nomeEdit.text()
        descricao = self.descricaoEdit.text()
        preco = self.precoEdit.text()

        if nome and descricao and preco:
            try:
                preco = float(preco) 
                produto = {"nome": nome, "descricao": descricao, "preco": preco}
                self.lista_produtos.append(produto) 
                self.label1.setText("Produto cadastrado com sucesso!")
                
                print(self.lista_produtos)
            except ValueError:
                self.label1.setText("Erro: Preço deve ser um número válido.")
        else:
            self.label1.setText("Erro: Todos os campos devem ser preenchidos.")
            
app = QApplication([])
janela = CadastroProdutos()
janela.show()
app.exec()