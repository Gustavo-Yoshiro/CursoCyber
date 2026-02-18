from PyQt6 import uic
from PyQt6.QtWidgets import QWidget, QMessageBox, QLineEdit
from PyQt6.QtCore import pyqtSignal
from Service.UsuarioService import UsuarioService
from utils.Validacao import Validadores
from UI.TelaGerente import TelaGerente
from UI.TelaAtendente import AtendenteWindow
from UI.TelaVeterinário import TelaVeterinario

class TelaLogin(QWidget):
    login_sucesso = pyqtSignal(object)  # Sinal emitido quando o login é bem-sucedido
    
    def __init__(self):
        super().__init__()
        uic.loadUi("Telas Veterinário CyberEdux/TelaLogin1.0.ui", self)

        self.pushButton_login.clicked.connect(self.fazer_login)
        
    def fazer_login(self):
        credencial = self.lineEdit_Usuario.text().strip()
        senha = self.lineEdit_SenhaUsuario.text().strip()
        
        # Validações básicas
        if not credencial or not senha:
            QMessageBox.warning(self, "Atenção", "Preencha todos os campos!")
            return
            
        if len(senha) < 6:
            QMessageBox.warning(self, "Atenção", "A senha deve ter pelo menos 6 caracteres!")
            return
            
        # Tentar autenticar como CPF ou Email
        usuario = None
        
        # Verifica se a credencial é um email
        if "@" in credencial:
            if not Validadores.validar_email(credencial):
                QMessageBox.warning(self, "Email Inválido", "O formato do email é inválido!")
                return
            usuario = UsuarioService.autenticar_por_email(credencial, senha)
        else:
            # Remove formatação do CPF se houver
            cpf = ''.join(filter(str.isdigit, credencial))
            if not Validadores.validar_cpf(cpf):
                QMessageBox.warning(self, "CPF Inválido", "O CPF informado não é válido!")
                return
            usuario = UsuarioService.autenticar_por_cpf(cpf, senha)
        
        if usuario:
            print(usuario.getPerfil())
            self.login_sucesso.emit(usuario)
            
            # Redirecionamento baseado no tipo de usuário
            if usuario.getPerfil() == 1:
                print('entrei')
                self.adm_window = TelaGerente(usuario)
                self.adm_window.show()
            elif usuario.getPerfil() == 2:
                self.atendente_window = TelaVeterinario(usuario)
                self.atendente_window.show()
            elif usuario.getPerfil() == 3:
                self.tutor_window = AtendenteWindow(usuario)
                self.tutor_window.show()
            else:
                QMessageBox.warning(self, "Erro", "Tipo de usuário não reconhecido")
                return
            
            self.close()  # Fecha a tela de login após sucesso
        else:
            QMessageBox.warning(self, "Falha no Login", "CPF ou senha incorretos")
            print(usuario)
            QMessageBox.warning(self, "Erro", "Credenciais inválidas!")
            self.lineEdit_SenhaUsuario.clear()  # Limpa o campo de senha
            self.lineEdit_SenhaUsuario.setFocus()  # Coloca o foco no campo de senha

