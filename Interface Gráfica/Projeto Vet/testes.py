from PyQt6.QtWidgets import QApplication
from UI.TelaLogin import TelaLogin
    
app = QApplication([])
    
    # Criar e mostrar a tela de login
login = TelaLogin()
login.login_sucesso.connect(lambda usuario: print(f"Usuário logado: {usuario.getNome()}"))
login.show()
    
app.exec()