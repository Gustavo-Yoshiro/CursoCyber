from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QWidget, QPushButton,QHBoxLayout

def alterar_label():
    label.setText("Texto Alterado!")

app= QApplication([])

janela = QMainWindow()
janela.setWindowTitle('Janela Básica')
janela.setGeometry(100,100,600,400)#x y largura altura

label = QLabel('Bem vindo ao PyQT6')

botao = QPushButton('Butão')

botao.clicked.connect(alterar_label)

layout_controles = QHBoxLayout()
# Adiciona botões lado a lado
botao1 = QPushButton("Botão 1")
botao2 = QPushButton("Botão 2")
botao3 = QPushButton("Botão 3")
layout_controles.addWidget(botao1)
layout_controles.addWidget(botao2)
layout_controles.addWidget(botao3)

janela.setCentralWidget(label)



widget_central = QWidget()
layout_principal = QVBoxLayout()
layout_principal.addWidget(label)
layout_principal.addWidget(botao)
layout_principal.addLayout(layout_controles)
widget_central.setLayout(layout_principal)


janela.setCentralWidget(widget_central)



janela.show()
app.exec()