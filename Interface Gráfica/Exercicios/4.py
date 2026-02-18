from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QWidget, QPushButton,QHBoxLayout
cont = 0
def alternar():
    if label.isVisible():
        label.setVisible(False)
    else:
        label.setVisible(True)

app= QApplication([])

janela = QMainWindow()
janela.setWindowTitle('Janela Básica')
janela.setGeometry(100,100,600,400)#x y largura altura

label = QLabel('Agora você me ve!')

botao_a = QPushButton('Alternar')

botao_a.clicked.connect(alternar)

janela.setCentralWidget(label)

widget_central = QWidget()
layout_principal = QVBoxLayout()
layout_principal.addWidget(label)
layout_principal.addWidget(botao_a)
widget_central.setLayout(layout_principal)


janela.setCentralWidget(widget_central)



janela.show()
app.exec()