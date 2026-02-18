from PyQt6.QtWidgets import (QMainWindow, QTableWidgetItem, QMessageBox, QHeaderView, QTableWidget)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.uic import loadUi
from Service.PetService import PetService
from Service.TutorService import TutorService
from Service.AtendimentoService import AtendimentoService

class AtendenteWindow(QMainWindow):
    def __init__(self, usuario_logado, parent=None):
        super().__init__(parent)
        loadUi("Telas Veterinário CyberEdux/TelaAtendente.ui", self)
        self.usuario = usuario_logado
        
        self.setup_ui()
        self.carregar_dados_iniciais()
        self.conectar_eventos()

    def setup_ui(self):
        """Configurações iniciais da interface"""
        self.setWindowTitle(f"Atendente - {self.usuario.getNome()}")
        self.resize(1200, 800)
        
        # Configuração padrão para todas as tabelas
        for tabela in [self.tableWidget_Pet, self.tableWidget_Tutores, self.tableWidget_Atendimento]:
            tabela.verticalHeader().setVisible(False)
            tabela.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
            tabela.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
            tabela.setSortingEnabled(True)
            tabela.horizontalHeader().setDefaultAlignment(Qt.AlignmentFlag.AlignLeft)
            tabela.setStyleSheet("QTableView {selection-background-color: #a6d4ff;}")

    def carregar_dados_iniciais(self):
        """Carrega todos os dados iniciais"""
        self.carregar_pets()
        self.carregar_tutores()
        self.carregar_atendimentos()

    def conectar_eventos(self):
        """Conecta todos os eventos de UI"""
        # Aba Pets
        self.pushButton_SalvarEditarPet.clicked.connect(self.abrir_janela_pet)
        self.pushButton_RemoverPet.clicked.connect(self.remover_pet)
        
        # Aba Tutores
        self.pushButton_SalvaEditarTutor.clicked.connect(self.abrir_janela_tutor)
        self.pushButton_RemoverTutor.clicked.connect(self.remover_tutor)
        
        # Aba Atendimentos
        self.pushButton_MarcarEditarConsulta.clicked.connect(self.abrir_janela_atendimento)
        self.pushButton_RemoverAtendimento.clicked.connect(self.remover_atendimento)

    # --- Métodos para Pets ---
    def carregar_pets(self):
        """Carrega todos os pets na tabela"""
        try:
            pets = PetService.listar_todos()
            self.tableWidget_Pet.setRowCount(0)
            self.tableWidget_Pet.setColumnCount(5)
            
            headers = ["ID", "Nome", "Espécie", "Raça", "Tutor"]
            self.tableWidget_Pet.setHorizontalHeaderLabels(headers)
            
            for row, pet in enumerate(pets):
                self.tableWidget_Pet.insertRow(row)
                
                # Preenche as colunas
                self.tableWidget_Pet.setItem(row, 0, QTableWidgetItem(str(pet['id'])))
                self.tableWidget_Pet.setItem(row, 1, QTableWidgetItem(pet['nome']))
                self.tableWidget_Pet.setItem(row, 2, QTableWidgetItem(pet['especie']))
                self.tableWidget_Pet.setItem(row, 3, QTableWidgetItem(pet['raca']))
                self.tableWidget_Pet.setItem(row, 4, QTableWidgetItem(pet.get('tutor_nome', '')))
                
            # Ajusta o layout das colunas
            self.tableWidget_Pet.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
            self.tableWidget_Pet.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
            self.tableWidget_Pet.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeMode.Interactive)
            self.tableWidget_Pet.horizontalHeader().setSectionResizeMode(3, QHeaderView.ResizeMode.Interactive)
            self.tableWidget_Pet.horizontalHeader().setSectionResizeMode(4, QHeaderView.ResizeMode.Stretch)
            
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Falha ao carregar pets:\n{str(e)}")
    def abrir_janela_pet(self):
        """Abre a janela de cadastro/edição de pet"""
        from UI.TelaCadastroPet import CadastroPetWindow
        janela = CadastroPetWindow(self.usuario)
        janela.pet_salvo.connect(self.carregar_pets)
        janela.exec()

    def remover_pet(self):
        """Remove o pet selecionado com confirmação"""
        if not self.tableWidget_Pet.selectedItems():
            QMessageBox.warning(self, "Aviso", "Selecione um pet para remover")
            return
            
        pet_id = int(self.tableWidget_Pet.item(self.tableWidget_Pet.currentRow(), 0).text())
        
        resposta = QMessageBox.question(
            self, "Confirmação", 
            "Tem certeza que deseja remover este pet?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if resposta == QMessageBox.StandardButton.Yes:
            try:
                if PetService.remover_pet(pet_id, self.usuario.id):
                    QMessageBox.information(self, "Sucesso", "Pet removido com sucesso!")
                    self.carregar_pets()
            except Exception as e:
                QMessageBox.critical(self, "Erro", f"Falha ao remover pet:\n{str(e)}")

    # --- Métodos para Tutores ---
    def carregar_tutores(self):
        """Carrega todos os tutores com colunas otimizadas"""
        try:
            tutores = TutorService.listar_todos()
            self.tableWidget_Tutores.setRowCount(0)
            self.tableWidget_Tutores.setColumnCount(5)
            
            headers = ["ID", "Nome", "CPF", "Telefone", "E-mail"]
            self.tableWidget_Tutores.setHorizontalHeaderLabels(headers)
            
            for row, tutor in enumerate(tutores):
                self.tableWidget_Tutores.insertRow(row)
                
                items = [
                    str(tutor.id),
                    tutor.nome or "",
                    tutor.cpf or "",
                    tutor.telefone or "",
                    tutor.email or ""
                ]
                
                for col, value in enumerate(items):
                    item = QTableWidgetItem(value)
                    item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                    self.tableWidget_Tutores.setItem(row, col, item)
            
            # Configuração específica de redimensionamento
            self.tableWidget_Tutores.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)  # ID
            self.tableWidget_Tutores.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)  # Nome
            self.tableWidget_Tutores.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)  # CPF
            self.tableWidget_Tutores.horizontalHeader().setSectionResizeMode(3, QHeaderView.ResizeMode.Interactive)  # Telefone
            self.tableWidget_Tutores.horizontalHeader().setSectionResizeMode(4, QHeaderView.ResizeMode.Stretch)  # E-mail
            
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Falha ao carregar tutores:\n{str(e)}")

    def abrir_janela_tutor(self):
        """Abre a janela de cadastro/edição de tutor"""
        from UI.TelaCadastroTutor import CadastroTutorWindow
        janela = CadastroTutorWindow(self.usuario)
        janela.tutor_salvo.connect(self.carregar_tutores)
        janela.exec()

    def remover_tutor(self):
        """Remove o tutor selecionado com confirmação"""
        if not self.tableWidget_Tutores.selectedItems():
            QMessageBox.warning(self, "Aviso", "Selecione um tutor para remover")
            return
            
        tutor_id = int(self.tableWidget_Tutores.item(self.tableWidget_Tutores.currentRow(), 0).text())
        
        resposta = QMessageBox.question(
            self, "Confirmação", 
            "Tem certeza que deseja remover este tutor?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if resposta == QMessageBox.StandardButton.Yes:
            try:
                if TutorService.remover_tutor(tutor_id, self.usuario.id):
                    QMessageBox.information(self, "Sucesso", "Tutor removido com sucesso!")
                    self.carregar_tutores()
            except Exception as e:
                QMessageBox.critical(self, "Erro", f"Falha ao remover tutor:\n{str(e)}")

    # --- Métodos para Atendimentos ---
    def carregar_atendimentos(self):
        """Carrega todos os atendimentos com layout otimizado"""
        try:
            atendimentos = AtendimentoService.listar_todos()
            self.tableWidget_Atendimento.setRowCount(0)
            self.tableWidget_Atendimento.setColumnCount(6)
            
            headers = ["ID", "Data", "Hora", "Pet", "Veterinário", "Tipo"]
            self.tableWidget_Atendimento.setHorizontalHeaderLabels(headers)
            
            for row, atendimento in enumerate(atendimentos):
                self.tableWidget_Atendimento.insertRow(row)
                
                # Formatação segura dos dados
                try:
                    data_formatada = atendimento.get_data_formatada() if hasattr(atendimento, 'get_data_formatada') else ""
                except:
                    data_formatada = ""
                
                try:
                    hora_formatada = atendimento.get_hora_formatada() if hasattr(atendimento, 'get_hora_formatada') else str(atendimento.hora)[:5]
                except:
                    hora_formatada = ""
                
                items = [
                    str(getattr(atendimento, 'id', '')),
                    data_formatada,
                    hora_formatada,
                    str(getattr(atendimento, 'pet_nome', '')),
                    str(getattr(atendimento, 'veterinario_nome', '')),
                    str(getattr(atendimento, 'tipo_atendimento', ''))
                ]
                
                for col, value in enumerate(items):
                    item = QTableWidgetItem(value)
                    item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                    self.tableWidget_Atendimento.setItem(row, col, item)
            
            # Configuração de redimensionamento das colunas
            header = self.tableWidget_Atendimento.horizontalHeader()
            header.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)  # ID
            header.setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)  # Data
            header.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)  # Hora
            header.setSectionResizeMode(3, QHeaderView.ResizeMode.Stretch)  # Pet
            header.setSectionResizeMode(4, QHeaderView.ResizeMode.Interactive)  # Veterinário
            header.setSectionResizeMode(5, QHeaderView.ResizeMode.Interactive)  # Tipo
            
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Falha ao carregar atendimentos:\n{str(e)}")
            import traceback
            traceback.print_exc()  # Isso ajudará a identificar o erro exato

    def abrir_janela_atendimento(self):
        """Abre a janela de agendamento/edição de atendimento"""
        from UI.TelaMarcarAtendimento import MarcarAtendimentoWindow
        janela = MarcarAtendimentoWindow(self.usuario)
        janela.atendimento_salvo.connect(self.carregar_atendimentos)
        janela.exec()

    def remover_atendimento(self):
        """Remove o atendimento selecionado com confirmação"""
        if not self.tableWidget_Atendimento.selectedItems():
            QMessageBox.warning(self, "Aviso", "Selecione um atendimento para remover")
            return
            
        atendimento_id = int(self.tableWidget_Atendimento.item(self.tableWidget_Atendimento.currentRow(), 0).text())
        
        resposta = QMessageBox.question(
            self, "Confirmação", 
            "Tem certeza que deseja remover este atendimento?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if resposta == QMessageBox.StandardButton.Yes:
            try:
                if AtendimentoService.remover_atendimento(atendimento_id, self.usuario.id):
                    QMessageBox.information(self, "Sucesso", "Atendimento removido com sucesso!")
                    self.carregar_atendimentos()
            except Exception as e:
                QMessageBox.critical(self, "Erro", f"Falha ao remover atendimento:\n{str(e)}")