from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QFormLayout, QComboBox, 
                            QDateEdit, QTimeEdit, QTextEdit, QPushButton, 
                            QMessageBox, QHBoxLayout)
from PyQt6.QtCore import pyqtSignal, QDate,Qt, QTime
import sqlite3

class MarcarAtendimentoWindow(QDialog):
    atendimento_salvo = pyqtSignal()
    
    def __init__(self, usuario_logado, dados_atendimento=None, parent=None):
        super().__init__(parent)
        self.usuario = usuario_logado
        self.dados = dados_atendimento
        self.setup_ui()
        self.carregar_dados()
        
    def setup_ui(self):
        """Configura a interface gráfica"""
        self.setWindowTitle("Marcar Atendimento" if not self.dados else "Editar Atendimento")
        self.setMinimumSize(500, 400)
        
        # Layout principal
        layout = QVBoxLayout()
        self.setLayout(layout)
        
        # Formulário
        form_layout = QFormLayout()
        form_layout.setLabelAlignment(Qt.AlignmentFlag.AlignRight)
        form_layout.setVerticalSpacing(15)

        # Data do atendimento
        self.date_edit = QDateEdit()
        self.date_edit.setDisplayFormat("dd/MM/yyyy")
        self.date_edit.setMinimumDate(QDate.currentDate())
        self.date_edit.setCalendarPopup(True)
        form_layout.addRow("Data:", self.date_edit)
        
        # Hora do atendimento
        self.time_edit = QTimeEdit()
        self.time_edit.setDisplayFormat("HH:mm")
        self.time_edit.setMinimumTime(QTime(8, 0))  # Horário de abertura
        self.time_edit.setMaximumTime(QTime(18, 0))  # Horário de fechamento
        form_layout.addRow("Hora:", self.time_edit)
        
        # Seleção de Pet
        self.combo_pet = QComboBox()
        self.combo_pet.setPlaceholderText("Selecione um pet")
        form_layout.addRow("Pet:", self.combo_pet)
        
        # Seleção de Veterinário
        self.combo_veterinario = QComboBox()
        self.combo_veterinario.setPlaceholderText("Selecione um veterinário")
        form_layout.addRow("Veterinário:", self.combo_veterinario)
        
        # Tipo de Atendimento
        self.combo_tipo = QComboBox()
        self.combo_tipo.setPlaceholderText("Selecione o tipo")
        form_layout.addRow("Tipo:", self.combo_tipo)
        
        # Descrição
        self.text_descricao = QTextEdit()
        self.text_descricao.setPlaceholderText("Descreva o motivo do atendimento...")
        self.text_descricao.setMaximumHeight(80)
        form_layout.addRow("Descrição:", self.text_descricao)
        
        layout.addLayout(form_layout)
        
        # Botões
        btn_layout = QHBoxLayout()
        btn_layout.addStretch()
        
        self.btn_salvar = QPushButton("Salvar")
        self.btn_salvar.setFixedWidth(100)
        self.btn_salvar.clicked.connect(self.salvar_atendimento)
        btn_layout.addWidget(self.btn_salvar)
        
        self.btn_cancelar = QPushButton("Cancelar")
        self.btn_cancelar.setFixedWidth(100)
        self.btn_cancelar.clicked.connect(self.reject)
        btn_layout.addWidget(self.btn_cancelar)
        
        layout.addLayout(btn_layout)

    def carregar_dados(self):
        """Carrega os dados nos comboboxes"""
        # Carregar pets
        pets = self.buscar_pets()
        self.combo_pet.clear()
        self.combo_pet.addItem("Selecione um pet", None)
        for pet in pets:
            self.combo_pet.addItem(f"{pet['nome']} (Tutor: {pet['tutor_nome']})", pet['id'])
        
        # Carregar veterinários
        veterinarios = self.buscar_veterinarios()
        self.combo_veterinario.clear()
        self.combo_veterinario.addItem("Selecione um veterinário", None)
        for vet in veterinarios:
            self.combo_veterinario.addItem(vet['nome'], vet['id'])
        
        # Carregar tipos de atendimento
        tipos = self.buscar_tipos_atendimento()
        self.combo_tipo.clear()
        self.combo_tipo.addItem("Selecione o tipo", None)
        for tipo in tipos:
            self.combo_tipo.addItem(tipo['nome'], tipo['id'])
        
        # Se for edição, preencher os campos
        if self.dados:
            self.date_edit.setDate(QDate.fromString(self.dados['data'], "yyyy-MM-dd"))
            self.time_edit.setTime(QTime.fromString(self.dados['hora'], "HH:mm"))
            
            index_pet = self.combo_pet.findData(self.dados['pet_id'])
            if index_pet > 0:
                self.combo_pet.setCurrentIndex(index_pet)
            
            index_vet = self.combo_veterinario.findData(self.dados['veterinario_id'])
            if index_vet > 0:
                self.combo_veterinario.setCurrentIndex(index_vet)
            
            index_tipo = self.combo_tipo.findData(self.dados['tipo_atendimento_id'])
            if index_tipo > 0:
                self.combo_tipo.setCurrentIndex(index_tipo)
            
            self.text_descricao.setPlainText(self.dados['descricao'] or "")

    def buscar_pets(self):
        """Busca todos os pets cadastrados"""
        try:
            conn = sqlite3.connect('clinica_veterinaria.db')
            cursor = conn.cursor()
            cursor.execute("""
                SELECT p.id, p.nome, t.nome as tutor_nome 
                FROM pets p
                JOIN tutores t ON p.tutor_id = t.id
                ORDER BY p.nome
            """)
            return [dict(zip(['id', 'nome', 'tutor_nome'], row)) for row in cursor.fetchall()]
        except sqlite3.Error as e:
            print("Erro ao buscar pets:", e)
            return []
        finally:
            conn.close()

    def buscar_veterinarios(self):
        """Busca todos os veterinários cadastrados"""
        try:
            conn = sqlite3.connect('clinica_veterinaria.db')
            cursor = conn.cursor()
            cursor.execute("""
                SELECT id, nome FROM usuarios 
                WHERE perfil_id = 2  -- ID do perfil de veterinário
                ORDER BY nome
            """)
            return [dict(zip(['id', 'nome'], row)) for row in cursor.fetchall()]
        except sqlite3.Error as e:
            print("Erro ao buscar veterinários:", e)
            return []
        finally:
            conn.close()

    def buscar_tipos_atendimento(self):
        """Busca todos os tipos de atendimento"""
        try:
            conn = sqlite3.connect('clinica_veterinaria.db')
            cursor = conn.cursor()
            cursor.execute("SELECT id, nome FROM tipos_atendimento ORDER BY nome")
            return [dict(zip(['id', 'nome'], row)) for row in cursor.fetchall()]
        except sqlite3.Error as e:
            print("Erro ao buscar tipos de atendimento:", e)
            return []
        finally:
            conn.close()

    def salvar_atendimento(self):
        """Valida e salva os dados do atendimento"""
        # Validação dos campos
        pet_id = self.combo_pet.currentData()
        veterinario_id = self.combo_veterinario.currentData()
        tipo_id = self.combo_tipo.currentData()
        
        if not all([pet_id, veterinario_id, tipo_id]):
            QMessageBox.warning(self, "Atenção", "Preencha todos os campos obrigatórios!")
            return
        
        # Coletar dados do formulário
        dados = {
            'data': self.date_edit.date().toString("yyyy-MM-dd"),
            'hora': self.time_edit.time().toString("HH:mm"),
            'pet_id': pet_id,
            'veterinario_id': veterinario_id,
            'tipo_atendimento_id': tipo_id,
            'descricao': self.text_descricao.toPlainText(),
            'atendente_id': self.usuario.getId()  
        }
        
        try:
            conn = sqlite3.connect('clinica_veterinaria.db')
            cursor = conn.cursor()
            
            if self.dados:  # Atualização
                cursor.execute("""
                    UPDATE atendimentos SET
                        data = ?, hora = ?, pet_id = ?, veterinario_id = ?,
                        tipo_atendimento_id = ?, descricao = ?, atendente_id = ?
                    WHERE id = ?
                """, (*dados.values(), self.dados['id']))
            else:  # Inserção
                cursor.execute("""
                    INSERT INTO atendimentos (
                        data, hora, pet_id, veterinario_id, tipo_atendimento_id,
                        descricao, atendente_id
                    ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """, tuple(dados.values()))
            
            conn.commit()
            QMessageBox.information(self, "Sucesso", "Atendimento salvo com sucesso!")
            self.atendimento_salvo.emit()
            self.accept()  # Fecha a janela com status de aceitação
            
        except sqlite3.Error as e:
            QMessageBox.critical(self, "Erro", f"Falha ao salvar atendimento:\n{str(e)}")
        finally:
            conn.close()