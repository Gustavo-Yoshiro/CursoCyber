from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton
class Janela(QWidget):
    def __init__(self):
        super().__init__()
        # Configuração inicial da janela
        self.setWindowTitle("Botão e Label")
        self.setGeometry(100, 100, 300, 200)
        # Criação dos widgets
        self.label = QLabel("Texto Original", self)
        self.botao = QPushButton("Clique para Mudar", self)
        # Layout para organizar os widgets
        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.botao)
        self.setLayout(layout)
        # Conecta o sinal "clicked" do botão ao slot (função)
        self.botao.clicked.connect(self.atualizar_label)
    def atualizar_label(self):
        # Altera o texto do QLabel quando o botão é clicado
            self.label.setText("Texto Alterado!")
        

# Executa a aplicação
if __name__ == "__main__":
    app = QApplication([])
    janela = Janela()
    janela.show()
    app.exec()