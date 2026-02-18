from PyQt6 import uic
from PyQt6.QtWidgets import QDialog, QMessageBox
from PyQt6.QtCore import pyqtSignal
from Service.UsuarioService import UsuarioService
from utils.Validacao import Validadores

class TelaCadastro(QDialog):
    cadastro_sucesso = pyqtSignal()
    
    def __init__(self, perfil, usuario_logado, dados_usuario=None):
        super().__init__()
        uic.loadUi("Telas Veterinário CyberEdux\TelaCadastro1.0.ui", self)
        
        self.perfil = perfil  # 2 = Veterinário, 3 = Atendente
        self.usuario_logado = usuario_logado
        self.dados_usuario = dados_usuario
        self.modo_edicao = dados_usuario is not None
        
        # Configurações iniciais
        self.setWindowTitle("Editar Usuário" if self.modo_edicao else "Cadastrar Novo Usuário")
        self.setFixedSize(self.size())
        
        # Configurar o spinbox de idade
        self.spin_idade.setMinimum(18)  # Idade mínima
        self.spin_idade.setMaximum(99)  # Idade máxima
        self.spin_idade.setDecimals(0)  # Apenas números inteiros
        self.input_CPF.setInputMask("999.999.999-99")
        
        # Configurar interface conforme o modo
        self.configurar_interface()
        
        # Preencher campos se for edição
        if self.modo_edicao:
            self.preencher_campos()
        
        # Conectar eventos
        self.pushButton_cadastrar.clicked.connect(self.salvar_usuario)

    def configurar_interface(self):
        """Configura a interface conforme o modo (edição/cadastro)"""
        if self.modo_edicao:
            self.pushButton_cadastrar.setText("Salvar Alterações")
            self.input_CPF.setEnabled(False)
            # Esconder campos de senha se não for alteração de senha
            self.frame_senha.setVisible(False)
        else:
            self.pushButton_cadastrar.setText("Cadastrar")

    def preencher_campos(self):
        """Preenche os campos com os dados do usuário existente"""
        if not self.dados_usuario:
            return
            
        self.input_nome.setText(self.dados_usuario.get('nome', ''))
        self.input_CPF.setText(self.dados_usuario.get('cpf', ''))
        self.input_telefone.setText(self.dados_usuario.get('telefone', ''))
        self.input_email.setText(self.dados_usuario.get('email', ''))
        
        # Preencher idade (usando value() do QDoubleSpinBox)
        idade = self.dados_usuario.get('idade', 18)
        self.spin_idade.setValue(idade if idade else 18)
        
        # Preencher gênero
        genero = self.dados_usuario.get('genero', '')
        index = self.comboBox_genero.findText(genero)
        if index >= 0:
            self.comboBox_genero.setCurrentIndex(index)
        

    def obter_dados_formulario(self):
        """Obtém e formata os dados do formulário"""
        return {
            'nome': self.input_nome.text().strip(),
            'cpf': self.input_CPF.text().strip().replace('.', '').replace('-', ''),
            'telefone': self.input_telefone.text().strip(),
            'email': self.input_email.text().strip(),
            'idade': int(self.spin_idade.value()),  # Obtém valor inteiro do spinbox
            'genero': self.comboBox_genero.currentText(),
            'perfil': self.perfil,
        }

    # ... (restante dos métodos permanecem iguais) ...

    def cadastrar_novo_usuario(self, dados):
        """Lógica para cadastrar novo usuário"""
        try:
            usuario = UsuarioService.criar_usuario(
                username=dados['nome'],
                senha=self.input_senha.text(),
                nome=dados['nome'],
                CPF=dados['cpf'],
                idade=dados['idade'], 
                telefone=dados['telefone'],
                email=dados['email'],
                genero=dados['genero'],
                perfil=self.perfil,
                id_usuario_criador=self.usuario_logado.getId()
            )
            
            if usuario:
                QMessageBox.information(self, "Sucesso", "Usuário cadastrado com sucesso!")
                self.cadastro_sucesso.emit()
                self.close()
        except Exception as e:
            self.mostrar_erro(f"Erro ao cadastrar: {str(e)}")

    def editar_usuario(self, dados):
        """Lógica para editar usuário existente"""
        try:
            dados_atualizacao = {
                'nome': dados['nome'],
                'telefone': dados['telefone'],
                'email': dados['email'],
                'idade': dados['idade'],  # Já vem como inteiro do spinbox
                'genero': dados['genero']
            }
        
            
            if UsuarioService.atualizar_usuario(
                self.dados_usuario['id'],
                dados_atualizacao,
                self.usuario_logado.getId()
            ):
                QMessageBox.information(self, "Sucesso", "Dados atualizados com sucesso!")
                self.cadastro_sucesso.emit()
                self.close()
        except Exception as e:
            self.mostrar_erro(f"Erro ao atualizar: {str(e)}")
    def salvar_usuario(self):
        """Salva o usuário (novo cadastro ou edição) com todas as validações"""
        # Obter dados do formulário
        dados = {
            'nome': self.input_nome.text().strip(),
            'cpf': self.input_CPF.text().strip().replace('.', '').replace('-', ''),
            'telefone': self.input_telefone.text().strip(),
            'email': self.input_email.text().strip(),
            'idade': int(self.spin_idade.value()),  # Valor inteiro do spinbox
            'genero': self.comboBox_genero.currentText(),
            'perfil': self.perfil
        }
    

        # Validações obrigatórias
        if not dados['nome']:
            QMessageBox.warning(self, "Campo obrigatório", "O nome é obrigatório!")
            self.input_nome.setFocus()
            return
            
        if not dados['cpf'] or not Validadores.validar_cpf(dados['cpf']):
            QMessageBox.warning(self, "CPF inválido", "Informe um CPF válido!")
            self.input_CPF.setFocus()
            return
            
            
        # Validações específicas para novo cadastro
        if not self.modo_edicao:
            senha = self.input_senha.text()
            confirmar_senha = self.input_confirmaSenha.text()
            
            if not senha or not confirmar_senha:
                QMessageBox.warning(self, "Senha obrigatória", "A senha e confirmação são obrigatórias!")
                self.input_senha.setFocus()
                return
                
            if senha != confirmar_senha:
                QMessageBox.warning(self, "Senhas diferentes", "As senhas não coincidem!")
                self.input_confirmaSenha.setFocus()
                return
                
            if len(senha) < 6:
                QMessageBox.warning(self, "Senha fraca", "A senha deve ter pelo menos 6 caracteres!")
                self.input_senha.setFocus()
                return
                
            dados['senha'] = senha

        # Tentar salvar no banco de dados
        try:
            if self.modo_edicao:
                self.editar_usuario(dados)
            else:
                self.cadastrar_novo_usuario(dados)
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Falha ao salvar usuário:\n{str(e)}")
    def mostrar_erro(self, mensagem):
        QMessageBox.critical(
            self,  # Parente da mensagem (a própria janela)
            "Erro",  # Título da janela
            mensagem,  # Mensagem de erro
            QMessageBox.StandardButton.Ok  # Botão OK
        )   