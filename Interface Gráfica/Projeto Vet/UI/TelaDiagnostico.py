from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
                            QTextEdit, QPushButton, QMessageBox, QFrame)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont

class DarDiagnosticoWindow(QDialog):
    diagnostico_salvo = pyqtSignal()  # Sinal emitido quando diagnóstico é salvo
    
    def __init__(self, atendimento, veterinario, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Registro de Diagnóstico")
        self.resize(700, 600)
        
        self.atendimento = atendimento
        self.veterinario = veterinario
        
        self.setup_ui()
        self.carregar_dados_atendimento()
        
    def setup_ui(self):
        """Configura toda a interface gráfica"""
        main_layout = QVBoxLayout()
        main_layout.setSpacing(15)
        
        # Seção de informações do atendimento
        info_frame = QFrame()
        info_frame.setFrameShape(QFrame.Shape.StyledPanel)
        info_layout = QVBoxLayout()
        
        # Estilo para labels de informação
        font_info = QFont()
        font_info.setBold(True)
        font_info.setPointSize(11)
        
        self.lbl_pet = QLabel()
        self.lbl_pet.setFont(font_info)
        self.lbl_tutor = QLabel()
        self.lbl_tutor.setFont(font_info)
        self.lbl_data = QLabel()
        self.lbl_data.setFont(font_info)
        self.lbl_veterinario = QLabel()
        self.lbl_veterinario.setFont(font_info)
        
        for widget in [self.lbl_pet, self.lbl_tutor, self.lbl_data, self.lbl_veterinario]:
            info_layout.addWidget(widget)
        
        info_frame.setLayout(info_layout)
        main_layout.addWidget(info_frame)
        
        # Seção de anamnese (se existir)
        if hasattr(self.atendimento, 'descricao') and self.atendimento.descricao:
            anamnese_frame = QFrame()
            anamnese_frame.setFrameShape(QFrame.Shape.StyledPanel)
            anamnese_layout = QVBoxLayout()
            
            lbl_anamnese = QLabel("<b>Anamnese:</b>")
            self.txt_anamnese = QTextEdit()
            self.txt_anamnese.setReadOnly(True)
            self.txt_anamnese.setPlainText(self.atendimento.descricao)
            
            anamnese_layout.addWidget(lbl_anamnese)
            anamnese_layout.addWidget(self.txt_anamnese)
            anamnese_frame.setLayout(anamnese_layout)
            main_layout.addWidget(anamnese_frame)
        
        # Seção de diagnóstico
        diag_frame = QFrame()
        diag_frame.setFrameShape(QFrame.Shape.StyledPanel)
        diag_layout = QVBoxLayout()
        
        lbl_diagnostico = QLabel("<b>Diagnóstico:</b>")
        self.txt_diagnostico = QTextEdit()
        self.txt_diagnostico.setPlaceholderText("Descreva o diagnóstico completo...")
        self.txt_diagnostico.setMinimumHeight(150)
        
        diag_layout.addWidget(lbl_diagnostico)
        diag_layout.addWidget(self.txt_diagnostico)
        diag_frame.setLayout(diag_layout)
        main_layout.addWidget(diag_frame)
        
        # Seção de tratamento
        tratamento_frame = QFrame()
        tratamento_frame.setFrameShape(QFrame.Shape.StyledPanel)
        tratamento_layout = QVBoxLayout()
        
        lbl_tratamento = QLabel("<b>Plano de Tratamento:</b>")
        self.txt_tratamento = QTextEdit()
        self.txt_tratamento.setPlaceholderText("Descreva o tratamento recomendado, medicações, dosagens, etc...")
        self.txt_tratamento.setMinimumHeight(150)
        
        tratamento_layout.addWidget(lbl_tratamento)
        tratamento_layout.addWidget(self.txt_tratamento)
        tratamento_frame.setLayout(tratamento_layout)
        main_layout.addWidget(tratamento_frame)
        
        # Botões
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(20)
        
        self.btn_salvar = QPushButton("Salvar Diagnóstico")
        self.btn_salvar.setStyleSheet("background-color: #4CAF50; color: white; padding: 8px;")
        self.btn_salvar.clicked.connect(self.salvar_diagnostico)
        
        self.btn_cancelar = QPushButton("Cancelar")
        self.btn_cancelar.setStyleSheet("background-color: #f44336; color: white; padding: 8px;")
        self.btn_cancelar.clicked.connect(self.reject)
        
        btn_layout.addWidget(self.btn_salvar)
        btn_layout.addWidget(self.btn_cancelar)
        main_layout.addLayout(btn_layout)
        
        self.setLayout(main_layout)
        
    def carregar_dados_atendimento(self):
        """Carrega os dados do atendimento de forma segura"""
        try:
            # Informações básicas
            pet_nome = getattr(self.atendimento, 'pet_nome', 'Não informado')
            self.lbl_pet.setText(f"<b>Pet:</b> {pet_nome}")
            
            tutor_name = getattr(self.atendimento, 'tutor_name', 'Não informado')
            self.lbl_tutor.setText(f"<b>Tutor:</b> {tutor_name}")
            
            data_formatada = (self.atendimento.get_data_formatada() 
                            if hasattr(self.atendimento, 'get_data_formatada') 
                            else 'Não informada')
            self.lbl_data.setText(f"<b>Data:</b> {data_formatada}")
            
            # Acesso ao nome do veterinário (usuário logado)
            vet_nome = "Não informado"
            if hasattr(self.veterinario, 'nome'):
                vet_nome = self.veterinario.nome
            elif hasattr(self.veterinario, 'getNome'):  # Se usar método getter
                vet_nome = self.veterinario.getNome()
            elif hasattr(self.veterinario, 'username'):  # Se o atributo for username
                vet_nome = self.veterinario.username
                
            self.lbl_veterinario.setText(f"<b>Veterinário Responsável:</b> {vet_nome}")
            
            # Carrega diagnóstico existente se houver
            if hasattr(self.atendimento, 'diagnostico') and self.atendimento.diagnostico:
                self.txt_diagnostico.setPlainText(self.atendimento.diagnostico)
                
            if hasattr(self.atendimento, 'tratamento') and self.atendimento.tratamento:
                self.txt_tratamento.setPlainText(self.atendimento.tratamento)
                
        except Exception as e:
            QMessageBox.warning(self, "Aviso", f"Erro ao carregar dados: {str(e)}")
    def salvar_diagnostico(self):
        """Valida e salva o diagnóstico de forma robusta"""
        diagnostico = self.txt_diagnostico.toPlainText().strip()
        tratamento = self.txt_tratamento.toPlainText().strip()
        
        if not diagnostico:
            QMessageBox.warning(self, "Campo obrigatório", "O diagnóstico é obrigatório!")
            return
            
        try:
            from Service.AtendimentoService import AtendimentoService
            
            # Obter o ID do veterinário de forma segura
            veterinario_id = None
            if hasattr(self.veterinario, 'id'):  # Se tiver atributo direto
                veterinario_id = self.veterinario.id
            elif hasattr(self.veterinario, 'getId'):  # Se tiver método getter
                veterinario_id = self.veterinario.getId()
            elif hasattr(self.veterinario, 'codigo'):  # Se usar outro nome
                veterinario_id = self.veterinario.codigo
                
            if not veterinario_id:
                raise ValueError("Não foi possível obter o ID do veterinário")
            
            if AtendimentoService.registrar_diagnostico(
                atendimento_id=self.atendimento.id,
                veterinario_id=veterinario_id,  # Usa o ID obtido
                diagnostico=diagnostico,
                tratamento=tratamento
            ):
                QMessageBox.information(self, "Sucesso", "Diagnóstico salvo com sucesso!")
                self.diagnostico_salvo.emit()
                self.accept()
            else:
                QMessageBox.warning(self, "Erro", "Falha ao salvar diagnóstico!")
                
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Erro ao salvar:\n{str(e)}")