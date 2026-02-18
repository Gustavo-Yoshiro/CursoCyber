from PyQt6.QtWidgets import (QApplication, QWidget, QGridLayout, QLabel, 
                            QLineEdit, QComboBox, QPushButton, QDateEdit)

class FormularioCadastro(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Cadastro de Cliente")
        self.setGeometry(100, 100, 500, 300)
        
        # Criação dos widgets
        lbl_nome = QLabel("Nome completo:")
        self.input_nome = QLineEdit()
        
        lbl_email = QLabel("E-mail:")
        self.input_email = QLineEdit()
        
        lbl_telefone = QLabel("Telefone:")
        self.input_telefone = QLineEdit()
        self.input_telefone.setInputMask("(00) 00000-0000")
        
        lbl_estado = QLabel("Estado:")
        self.combo_estado = QComboBox()
        self.combo_estado.addItems(["SP", "RJ", "MG", "RS", "PR"])
        
        lbl_nascimento = QLabel("Data de Nascimento:")
        self.date_nascimento = QDateEdit()
        self.date_nascimento.setDisplayFormat("dd/MM/yyyy")
        
        btn_salvar = QPushButton("Salvar Cadastro")
        btn_salvar.clicked.connect(self.salvar_cadastro)
        
        # Configuração do layout em grade
        grid = QGridLayout()
        grid.setSpacing(10)
        
        # Adicionando widgets ao grid (linha, coluna)
        grid.addWidget(lbl_nome, 0, 0)
        grid.addWidget(self.input_nome, 0, 1, 1, 2)  # Ocupa 1 linha, 2 colunas

        grid.addWidget(lbl_email, 1, 0)
        grid.addWidget(self.input_email, 1, 1, 1, 2)
        
        grid.addWidget(lbl_telefone, 2, 0)
        grid.addWidget(self.input_telefone, 2, 1)
        
        grid.addWidget(lbl_estado, 2, 2)
        grid.addWidget(self.combo_estado, 2, 3)
        
        grid.addWidget(lbl_nascimento, 3, 0)
        grid.addWidget(self.date_nascimento, 3, 1)
        
        grid.addWidget(btn_salvar, 4, 0, 1, 4)  # Ocupa 1 linha e 4 colunas
        
        self.setLayout(grid)
    
    def salvar_cadastro(self):
        # Aqui implementaríamos a lógica para salvar os dados
        print("Cadastro salvo com sucesso!")

app = QApplication([])
form = FormularioCadastro()
form.show()
app.exec()