from PyQt6.QtWidgets import QDialog, QMessageBox
from PyQt6.uic import loadUi
from PyQt6.QtCore import pyqtSignal
from Service.TutorService import TutorService
from utils.Validacao import Validadores

class CadastroTutorWindow(QDialog):
    tutor_salvo = pyqtSignal()

    def __init__(self, usuario_logado, dados_tutor=None, parent=None):
        super().__init__(parent)
        loadUi("Telas Veterinário CyberEdux/TelaCadastroTutorAtendente.ui", self)
        
        self.usuario = usuario_logado
        self.dados = dados_tutor
        
        # Configurações iniciais
        self.pushButton_CadastrarTutor.setText("Atualizar" if self.dados else "Cadastrar")
        
        # Configurar máscaras
        self.lineEdit_CPFTutor.setInputMask("000.000.000-00")
        self.lineEdit_TelefoneTutor.setInputMask("(00) 00000-0000")
        
        # Conectar sinais
        self.pushButton_CadastrarTutor.clicked.connect(self.salvar_tutor)
        self.btn_cancelar.clicked.connect(self.close)
        
        if self.dados:
            self.preencher_formulario()

    def preencher_formulario(self):
        """Preenche os campos com dados existentes"""
        self.lineEdit_NomeTutor.setText(self.dados.nome)
        self.lineEdit_CPFTutor.setText(self.dados.cpf)
        
        # Configura o gênero baseado nos dados existentes
        if hasattr(self.dados, 'genero'):
            index = self.combo_genero.findText(self.dados.genero)
            if index >= 0:
                self.combo_genero.setCurrentIndex(index)
            else:
                # Se não encontrar, define o primeiro item como padrão
                self.combo_genero.setCurrentIndex(0)
            
        self.lineEdit_TelefoneTutor.setText(self.dados.telefone)
        self.lineEdit_EmailTutor.setText(self.dados.email)
        self.lineEdit_EnderecoTutor.setText(self.dados.endereco)

    def salvar_tutor(self):
        """Salva ou atualiza o tutor"""
        try:
            dados = {
                'nome': self.lineEdit_NomeTutor.text().strip(),
                'cpf': self.lineEdit_CPFTutor.text().replace(".", "").replace("-", ""),
                'genero': self.combo_genero.currentText(),  # Pega o texto selecionado
                'telefone': self.lineEdit_TelefoneTutor.text().replace("(", "").replace(")", "").replace(" ", "").replace("-", ""),
                'email': self.lineEdit_EmailTutor.text().strip(),
                'endereco': self.lineEdit_EnderecoTutor.text().strip(),
            }
            
            # Validações
            erros = []
            if not dados['nome']:
                erros.append("Informe o nome")
            if not Validadores.validar_cpf(dados['cpf']):
                erros.append("CPF inválido")
            if not dados['genero']:
                erros.append("Selecione o gênero")
            if len(dados['telefone']) < 11:  # (00) 00000-0000 tem 11 dígitos
                erros.append("Telefone inválido")
            if dados['email'] and not Validadores.validar_email(dados['email']):
                erros.append("Email inválido")
                
            if erros:
                QMessageBox.warning(self, "Atenção", "Corrija os seguintes erros:\n\n• " + "\n• ".join(erros))
                return
                
            if self.dados:
                success = TutorService.atualizar_tutor(
                    id_tutor=self.dados.id,
                    nome=dados['nome'],
                    genero=dados['genero'],
                    telefone=dados['telefone'],
                    email=dados['email'],
                    endereco=dados['endereco'],
                )
                msg = "Tutor atualizado com sucesso!" if success else "Falha ao atualizar tutor"
            else:
                tutor = TutorService.cadastrar_tutor(**dados)
                msg = "Tutor cadastrado com sucesso!" if tutor else "Falha ao cadastrar tutor"
                success = tutor is not None
                
            if success:
                QMessageBox.information(self, "Sucesso", msg)
                self.tutor_salvo.emit()
                self.close()
            else:
                QMessageBox.warning(self, "Erro", msg)
            
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Falha ao salvar tutor: {str(e)}")