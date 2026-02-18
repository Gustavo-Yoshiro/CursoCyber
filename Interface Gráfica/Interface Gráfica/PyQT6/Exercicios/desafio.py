from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel, QVBoxLayout, QWidget, QPushButton,QHBoxLayout
a = 0
b = 0
    
def aumentar_a():
    global a
    global b
    a += 1
    label_a.setText(f'Candidato A\n{a}')
    if a> b:
        vencedor = 'a'
    elif b>a:
        vencedor = 'b'
    else:
        vencedor = 'empatou'
    if a + b >= 10:
        botao_a.setVisible(False)
        botao_b.setVisible(False)
        label_b.setVisible(False)
        if vencedor == 'empatou':
            label_a.setText('Não há vencedor, empate!')
        else:
            label_a.setText(f'O vencedor foi o candidato {vencedor}')

def aumentar_b():
    global a
    global b

    b += 1
    label_b.setText(f'Candidato B\n{b}')
    if a> b:
        vencedor = 'a'
    elif b>a:
        vencedor = 'b'
    else:
        vencedor = 'empatou'
    if a + b >= 10:
        botao_a.setVisible(False)
        botao_b.setVisible(False)
        label_b.setVisible(False)
        if vencedor == 'empatou':
            label_a.setText('Não há vencedor, empate!')
        else:
            label_a.setText(f'O vencedor foi o candidato {vencedor}')

app= QApplication([])

janela = QMainWindow()
janela.setWindowTitle('Janela Básica')
janela.setGeometry(100,100,600,400)#x y largura altura

label_a = QLabel(f'Candidato A\n{a}')

label_b = QLabel(f'Candidato B\n{b}')

botao_a = QPushButton('Votar A')

botao_b = QPushButton('Votar B')

botao_a.clicked.connect(aumentar_a)

botao_b.clicked.connect(aumentar_b)


widget_central = QWidget()
layout_principal = QVBoxLayout()
layout_principal.addWidget(label_a)
layout_principal.addWidget(label_b)
layout_principal.addWidget(botao_a)
layout_principal.addWidget(botao_b)
widget_central.setLayout(layout_principal)


janela.setCentralWidget(widget_central)



janela.show()
app.exec()