import sys
from PyQt6.QtWidgets import QApplication, QDialog, QMainWindow, QMessageBox
from PyQt6.uic import loadUi

class LoginWindow(QDialog):
    def __init__(self):
        super().__init__()
        loadUi("interfaces/login.ui", self)
        self.btn_login.clicked.connect(self.verificar_login)
        
    def verificar_login(self):
        usuario = self.input_usuario.text()
        senha = self.input_senha.text()
        
        # Simulação de autenticação - substitua por consulta ao banco de dados
        usuarios = {
            "atendente": {"senha": "123", "tipo": "atendente"},
            "vet": {"senha": "456", "tipo": "veterinario"}
        }
        
        if usuario in usuarios and senha == usuarios[usuario]["senha"]:
            self.redirecionar_usuario(usuarios[usuario]["tipo"])
            self.close()
        else:
            QMessageBox.warning(self, "Erro", "Credenciais inválidas!")
    
    def redirecionar_usuario(self, tipo_usuario):
        """Redireciona para a janela correta baseada no tipo de usuário"""
        if tipo_usuario == "atendente":
            self.atendente_window = MainWindowAtendente()
            self.atendente_window.show()
        elif tipo_usuario == "veterinario":
            self.vet_window = MainWindowVeterinario()
            self.vet_window.show()
class LoginWindow(QDialog):

    
    def __init__(self):
        super().__init__()
        loadUi("interfaces/login.ui", self)
        self.btn_login.clicked.connect(self.verificar_login)
        
    def verificar_login(self):
        usuario = self.input_usuario.text()
        senha = self.input_senha.text()
        
        # Simulação de autenticação - substitua por sua lógica real
        if usuario == "atendente" and senha == "123":
            self.atendente_window = MainWindowAtendente()
            self.atendente_window.show()
            self.close()
        elif usuario == "vet" and senha == "456":
            self.vet_window = MainWindowVeterinario()
            self.vet_window.show()
            self.close()
        else:
            QMessageBox.warning(self, "Erro", "Credenciais inválidas!")


class MainWindowAtendente(QMainWindow):
    """Janela principal do atendente com funções específicas"""
    def __init__(self):
        super().__init__()
        loadUi("interfaces/main_atendente.ui", self)
        
        # Conectar botões
        self.btn_cadastrar_animal.clicked.connect(self.abrir_cadastro_animal)
        self.btn_agendar_consulta.clicked.connect(self.abrir_agenda)
        self.btn_sair.clicked.connect(self.close)
        
    def abrir_cadastro_animal(self):
        self.cadastro_window = CadastroAnimalWindow()
        self.cadastro_window.exec()
        
    def abrir_agenda(self):
        self.agenda_window = AgendaConsultaWindow()
        self.agenda_window.exec()


class MainWindowVeterinario(QMainWindow):
    """Janela principal do veterinário com funções específicas"""
    def __init__(self):
        super().__init__()
        loadUi("interfaces/main_veterinario.ui", self)
        
        # Conectar botões
        self.btn_dar_diagnostico.clicked.connect(self.abrir_diagnostico)
        self.btn_ver_historico.clicked.connect(self.abrir_historico)
        self.btn_sair.clicked.connect(self.close)
        
    def abrir_diagnostico(self):
        self.diagnostico_window = DiagnosticoWindow()
        self.diagnostico_window.exec()
        
    def abrir_historico(self):
        self.historico_window = HistoricoAnimalWindow()
        self.historico_window.exec()


class CadastroAnimalWindow(QDialog):
    """Janela de cadastro de animais (acessível pelo atendente)"""
    def __init__(self):
        super().__init__()
        loadUi("interfaces/cadastro_animal.ui", self)
        self.btn_salvar.clicked.connect(self.salvar_animal)
        self.btn_cancelar.clicked.connect(self.close)
        
    def salvar_animal(self):
        # Implementar lógica de salvamento
        QMessageBox.information(self, "Sucesso", "Animal cadastrado!")
        self.close()


class AgendaConsultaWindow(QDialog):
    """Janela para agendar consultas (acessível pelo atendente)"""
    def __init__(self):
        super().__init__()
        loadUi("interfaces/agenda_consulta.ui", self)
        self.btn_agendar.clicked.connect(self.agendar_consulta)
        self.btn_cancelar.clicked.connect(self.close)
        
    def agendar_consulta(self):
        # Implementar lógica de agendamento
        QMessageBox.information(self, "Sucesso", "Consulta agendada!")
        self.close()


class DiagnosticoWindow(QDialog):
    """Janela de diagnóstico (acessível pelo veterinário)"""
    def __init__(self):
        super().__init__()
        loadUi("interfaces/diagnostico_dialog.ui", self)
        self.btn_confirmar.clicked.connect(self.registrar_diagnostico)
        self.btn_cancelar.clicked.connect(self.close)
        
    def registrar_diagnostico(self):
        # Implementar lógica de diagnóstico
        QMessageBox.information(self, "Sucesso", "Diagnóstico registrado!")
        self.close()


class HistoricoAnimalWindow(QDialog):
    """Janela de histórico do animal (acessível pelo veterinário)"""
    def __init__(self):
        super().__init__()
        loadUi("interfaces/historico_animal.ui", self)
        self.btn_buscar.clicked.connect(self.buscar_historico)
        self.btn_fechar.clicked.connect(self.close)
        
    def buscar_historico(self):
        # Implementar lógica de busca
        QMessageBox.information(self, "Info", "Histórico carregado")


def main():
    app = QApplication(sys.argv)
    
    # Iniciar com a tela de login
    login_window = LoginWindow()
    login_window.exec()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()