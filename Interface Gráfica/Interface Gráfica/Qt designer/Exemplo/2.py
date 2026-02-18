from PyQt6 import uic
from PyQt6.QtWidgets import (QApplication, QWidget)
class MinhaJanela(QWidget):
    def __init__(self):
        super().__init__()
        uic.loadUi("Exemplo/exemplo2.ui", self)
        self.entrarButton.clicked.connect(self.pegatexto)
    def pegatexto(self):
        email = self.loginEdit.text()
        senha = self.senhaEdit.text()
        if email == 'gustavo@gmail.com' and senha == '123':
            self.label1.setText('Login efetuado com sucesso!')
        else:
            self.label1.setText('Email ou senha incorreto!')
app = QApplication([])
janela = MinhaJanela()  # Criando a instância correta
janela.show()
app.exec()