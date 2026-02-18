from PyQt6 import uic
from PyQt6.QtWidgets import QMainWindow, QMessageBox
from PyQt6.QtGui import QIntValidator
from Service.TutorService import TutorService
from utils.Validacao import Validadores

class TelaCadastroTutor(QMainWindow):
    def __init__(self, usuario_atendente):
        super().__init__()
        # Carrega o arquivo UI diretamente
        uic.loadUi("ui/TelaCadastroTutorAtendente.ui", self)
        
        self.usuario_atendente = usuario_atendente
        
        # Configurações iniciais
        self.setWindowTitle("Cadastrar Novo Tutor")
        self.setFixedSize(self.size())  # Tamanho fixo
        
        # Configurar máscaras/validações
        self.input_cpf.setInputMask("999.999.999-99")
        
        # Conectar eventos
        self.btn_cadastrar.clicked.connect(self.cadastrar_tutor)

    def cadastrar_tutor(self):
        """Realiza o cadastro de um novo tutor"""
        # Obter dados do formulário
        nome = self.input_nome.text().strip()
        cpf = self.input_cpf.text().strip()
        telefone = self.input_telefone.text().strip()
        email = self.input_email.text().strip()
        endereco = self.input_endereco.toPlainText().strip()
        
        # Validações básicas
        if not all([nome, cpf, telefone]):
            QMessageBox.warning(self, "Atenção", "Preencha todos os campos obrigatórios!")
            return
            
        # Remover formatação do CPF para validação
        cpf_limpo = ''.join(filter(str.isdigit, cpf))
        
        if not Validadores.validar_cpf(cpf_limpo):
            QMessageBox.warning(self, "CPF Inválido", "O CPF informado não é válido!")
            return
            
        if email and not Validadores.validar_email(email):
            QMessageBox.warning(self, "Email Inválido", "O email informado não é válido!")
            return
            
        # Verificar se CPF já está cadastrado
        if TutorService.buscar_tutor_por_cpf(cpf_limpo):
            QMessageBox.warning(self, "CPF Existente", "Este CPF já está cadastrado no sistema!")
            return
            
        # Criar o novo tutor
        try:
            tutor = TutorService.cadastrar_tutor(
                nome=nome,
                cpf=cpf_limpo,
                telefone=telefone,
                email=email if email else None,
                endereco=endereco if endereco else None,
                id_usuario=self.usuario_atendente.getId()
            )
            
            if tutor:
                QMessageBox.information(
                    self, 
                    "Sucesso", 
                    f"Tutor cadastrado com sucesso!\n\nNome: {nome}\nCPF: {cpf}"
                )
                self.limpar_formulario()
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Ocorreu um erro ao cadastrar: {str(e)}")

    def limpar_formulario(self):
        """Limpa todos os campos do formulário"""
        self.input_nome.clear()
        self.input_cpf.clear()
        self.input_telefone.clear()
        self.input_email.clear()
        self.input_endereco.clear()
        self.input_nome.setFocus()

