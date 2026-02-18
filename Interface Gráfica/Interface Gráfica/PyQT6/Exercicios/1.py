from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QWidget, QPushButton,QHBoxLayout

def alternar():
    if label.text() == 'Desligado':
        label.setText('Ligado')
    else:
        label.setText('Desligado')

app= QApplication([])

janela = QMainWindow()
janela.setWindowTitle('Janela Básica')
janela.setGeometry(100,100,600,400)#x y largura altura

label = QLabel('Desligado')

botao = QPushButton('Butão')

botao.clicked.connect(alternar)

janela.setCentralWidget(label)




widget_central = QWidget()
layout_principal = QVBoxLayout()
layout_principal.addWidget(label)
layout_principal.addWidget(botao)
widget_central.setLayout(layout_principal)


janela.setCentralWidget(widget_central)



janela.show()
app.exec()