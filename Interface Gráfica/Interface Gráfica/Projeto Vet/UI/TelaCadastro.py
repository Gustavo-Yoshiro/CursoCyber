from PyQt6 import uic
from PyQt6.QtWidgets import QMainWindow, QMessageBox
from Service.UsuarioService import UsuarioService
from utils.Validacao import Validadores
from PyQt6.QtGui import QIntValidator
from utils.Criptografia import Criptografia

class TelaCadastro(QMainWindow):
    def __init__(self, usuario_gerente):
        super().__init__()
        # Carrega o arquivo UI diretamente
        uic.loadUi("ui/TelaCadastro.ui", self)
        
        self.usuario_gerente = usuario_gerente
        
        # Configurações iniciais
        self.setWindowTitle("Cadastrar Novo Usuário")
        self.setFixedSize(self.size())  # Tamanho fixo
        
        # Configurar combobox de perfil
        self.combo_perfil.addItem("Atendente", Perfil.ATENDENTE)
        self.combo_perfil.addItem("Veterinário", Perfil.VETERINARIO)
        
        # Conectar eventos
        self.btn_cadastrar.clicked.connect(self.cadastrar_usuario)
        
        # Configurar máscaras/validações
        self.input_cpf.setInputMask("999.999.999-99")
        self.input_idade.setValidator(QIntValidator(18, 99, self))

    def cadastrar_usuario(self):
        """Realiza o cadastro de um novo usuário"""
        # Obter dados do formulário
        nome = self.input_nome.text().strip()
        cpf = self.input_cpf.text().strip()
        email = self.input_email.text().strip()
        idade = self.input_idade.text().strip()
        genero = self.combo_genero.currentText()
        senha = self.input_senha.text()
        confirmar_senha = self.input_confirmar_senha.text()
        perfil = self.combo_perfil.currentData()
        
        # Validações
        if not all([nome, cpf, senha, confirmar_senha]):
            QMessageBox.warning(self, "Atenção", "Preencha todos os campos obrigatórios!")
            return
            
        if not Validadores.validar_cpf(cpf):
            QMessageBox.warning(self, "CPF Inválido", "O CPF informado não é válido!")
            return
            
        if email and not Validadores.validar_email(email):
            QMessageBox.warning(self, "Email Inválido", "O email informado não é válido!")
            return
            
        if senha != confirmar_senha:
            QMessageBox.warning(self, "Atenção", "As senhas não coincidem!")
            return
            
        if len(senha) < 6:
            QMessageBox.warning(self, "Senha Fraca", "A senha deve ter pelo menos 6 caracteres!")
            return
            
        # Verificar se CPF já está cadastrado
        if UsuarioService.buscar_usuario_por_cpf(cpf):
            QMessageBox.warning(self, "CPF Existente", "Este CPF já está cadastrado no sistema!")
            return
            
        # Verificar se email já está cadastrado (se fornecido)
        if email and UsuarioService.buscar_usuario_por_email(email):
            QMessageBox.warning(self, "Email Existente", "Este email já está cadastrado no sistema!")
            return
            
        # Criar o novo usuário
        try:
            usuario = UsuarioService.criar_usuario(
                username=cpf,  # Usamos o CPF como username
                senha=senha,
                nome=nome,
                telefone="",  # Pode ser preenchido depois
                email=email,
                perfil=perfil,
                idade=idade if idade else None,
                genero=genero if genero else None,
                id_usuario_criador=self.usuario_gerente.getId()
            )
            
            if usuario:
                QMessageBox.information(
                    self, 
                    "Sucesso", 
                    f"{perfil.value} cadastrado(a) com sucesso!\n\nCPF: {cpf}\nSenha temporária: {senha}"
                )
                self.limpar_formulario()
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Ocorreu um erro ao cadastrar: {str(e)}")

    def limpar_formulario(self):
        """Limpa todos os campos do formulário"""
        self.input_nome.clear()
        self.input_cpf.clear()
        self.input_email.clear()
        self.input_idade.clear()
        self.combo_genero.setCurrentIndex(0)
        self.input_senha.clear()
        self.input_confirmar_senha.clear()
        self.combo_perfil.setCurrentIndex(0)
        self.input_nome.setFocus()

