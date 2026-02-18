from PyQt6 import uic
from PyQt6.QtWidgets import (QApplication, QMainWindow)
class MinhaJanela(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("Exemplo/exemploui.ui", self)
        self.botao1.clicked.connect(self.pegatexto)
    def teste(self):
        self.label.setText("Clicou no botão 1")
    def pegatexto(self):
        print(self.input1.text())

app = QApplication([])
janela = MinhaJanela()  # Criando a instância correta
janela.show()
app.exec()