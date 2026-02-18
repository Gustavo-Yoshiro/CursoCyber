from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QWidget, QPushButton,QHBoxLayout

def clicar_a():
    label.setText('Botão A pressionado')

def clicar_b():
    label.setText('Botão B pressionado')

app= QApplication([])

janela = QMainWindow()
janela.setWindowTitle('Janela Básica')
janela.setGeometry(100,100,600,400)#x y largura altura

label = QLabel('Nenhum Botão pressionado')

botao_a = QPushButton('Botão A')

botao_b = QPushButton('Botão B')

botao_a.clicked.connect(clicar_a)

botao_b.clicked.connect(clicar_b)

janela.setCentralWidget(label)

widget_central = QWidget()
layout_principal = QVBoxLayout()
layout_principal.addWidget(label)
layout_principal.addWidget(botao_a)
layout_principal.addWidget(botao_b)
widget_central.setLayout(layout_principal)


janela.setCentralWidget(widget_central)



janela.show()
app.exec()