from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QWidget, QPushButton,QHBoxLayout
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont

cont = 0
def aumentar():
    global cont

    cont += 1
    label.setText(str(cont))
    if cont > 0:
        label.setStyleSheet("color: green;") 

def diminuir():
    global cont

    cont -= 1
    label.setText(str(cont))
    if cont < 0:
        label.setStyleSheet("color: red;")  

app= QApplication([])

janela = QMainWindow()
janela.setWindowTitle('Janela Básica')
janela.setGeometry(100,100,600,400)#x y largura altura

label = QLabel(str(cont))
label.setFont(QFont("Arial", 40))
label.setAlignment(Qt.AlignmentFlag.AlignCenter)

botao_a = QPushButton('Aumentar')

botao_b = QPushButton('Diminuir')

botao_a.clicked.connect(aumentar)

botao_b.clicked.connect(diminuir)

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