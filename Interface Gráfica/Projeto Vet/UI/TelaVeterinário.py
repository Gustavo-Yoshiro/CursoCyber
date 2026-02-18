from PyQt6.QtWidgets import QMainWindow, QMessageBox, QTableWidgetItem, QHeaderView
from PyQt6.QtCore import Qt
from PyQt6.uic import loadUi
from UI.TelaDiagnostico import DarDiagnosticoWindow
from Service.AtendimentoService import AtendimentoService
from Persistencia.Entidades.Atendimento import Atendimento

class TelaVeterinario(QMainWindow):
    def __init__(self, usuario_logado, parent=None):
        super().__init__(parent)
        loadUi("Telas Veterinário CyberEdux/TelaVeterinário.ui", self)
        
        self.usuario_logado = usuario_logado
        self.atendimento_selecionado = None
        
        # Conectar botões e eventos
        self.pushButton_DarDiagnostico.clicked.connect(self.abrir_tela_diagnostico)
        self.pushButton_RemoverAtendimento.clicked.connect(self.remover_atendimento)
        self.tableWidget_Atendimentos.itemSelectionChanged.connect(self.selecionar_atendimento)
        
        # Carregar atendimentos
        self.carregar_atendimentos()

    def carregar_atendimentos(self):
        """Carrega a lista de atendimentos pendentes na tabela"""
        try:
            self.tableWidget_Atendimentos.setRowCount(0)
            atendimentos = AtendimentoService.listar_todos()
            
            colunas = ["ID", "Data", "Hora", "Pet", "Tutor", "Veterinário", "Tipo"]
            self.tableWidget_Atendimentos.setColumnCount(len(colunas))
            self.tableWidget_Atendimentos.setHorizontalHeaderLabels(colunas)
            
            for row, atendimento in enumerate(atendimentos):
                self.tableWidget_Atendimentos.insertRow(row)
                
                items = [
                    str(atendimento.id),
                    atendimento.get_data_formatada(),
                    atendimento.get_hora_formatada(),
                    atendimento.pet_nome or f"Pet ID: {atendimento.pet_id}",
                    atendimento.tutor_name or f"Tutor ID: {atendimento.tutor_id}",
                    atendimento.veterinario_nome or f"Vet ID: {atendimento.veterinario_id}",
                    atendimento.tipo_atendimento_nome or atendimento.tipo_atendimento or f"Tipo ID: {atendimento.tipo_atendimento_id}"
                ]
                
                for col, value in enumerate(items):
                    item = QTableWidgetItem(str(value))
                    item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                    self.tableWidget_Atendimentos.setItem(row, col, item)
            
            # Configuração visual da tabela
            header = self.tableWidget_Atendimentos.horizontalHeader()
            for i in range(len(colunas)):
                header.setSectionResizeMode(i, QHeaderView.ResizeMode.ResizeToContents)
            header.setSectionResizeMode(3, QHeaderView.ResizeMode.Stretch)  # Pet
            
            self.tableWidget_Atendimentos.sortItems(1, Qt.SortOrder.DescendingOrder)
            
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Falha ao carregar atendimentos:\n{str(e)}")
            import traceback
            traceback.print_exc()

    def selecionar_atendimento(self):
        """Atualiza o atendimento selecionado quando muda a seleção na tabela"""
        selected = self.tableWidget_Atendimentos.currentRow()
        
        if selected == -1:  # Nada selecionado
            self.atendimento_selecionado = None
            return
            
        try:
            # Obtém o ID da coluna 0 da linha atual
            atendimento_id = int(self.tableWidget_Atendimentos.item(selected, 0).text())
            
            # Busca o atendimento e verifica o formato dos dados
            dados_atendimento = AtendimentoService.buscar_por_id(atendimento_id)
            
            if isinstance(dados_atendimento, dict):
                # Se for dicionário, cria o objeto Atendimento
                self.atendimento_selecionado = Atendimento(**dados_atendimento)
            elif hasattr(dados_atendimento, 'id'):  # Se já for objeto Atendimento
                self.atendimento_selecionado = dados_atendimento
            else:
                raise ValueError("Formato de dados do atendimento inválido")
                
        except ValueError as ve:
            QMessageBox.critical(self, "Erro", f"Formato de dados inválido:\n{str(ve)}")
            self.atendimento_selecionado = None
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Falha ao carregar atendimento:\n{str(e)}")
            self.atendimento_selecionado = None
    def abrir_tela_diagnostico(self):
        """Abre a tela de diagnóstico para o atendimento selecionado"""
        if not self.atendimento_selecionado:
            QMessageBox.warning(self, "Aviso", "Selecione um atendimento primeiro!")
            return
            
        self.tela_diagnostico = DarDiagnosticoWindow(
            atendimento=self.atendimento_selecionado,
            veterinario=self.usuario_logado,
            parent=self
        )
        self.tela_diagnostico.diagnostico_salvo.connect(self.atualizar_apos_diagnostico)
        self.tela_diagnostico.show()

    def atualizar_apos_diagnostico(self):
        """Atualiza a lista após salvar um diagnóstico"""
        self.carregar_atendimentos()
        QMessageBox.information(self, "Sucesso", "Diagnóstico salvo com sucesso!")

    def remover_atendimento(self):
        """Remove o atendimento selecionado com confirmação"""
        if not self.atendimento_selecionado:
            QMessageBox.warning(self, "Aviso", "Selecione um atendimento primeiro!")
            return
            
        resposta = QMessageBox.question(
            self, "Confirmação", 
            f"Tem certeza que deseja remover o atendimento {self.atendimento_selecionado.id}?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if resposta == QMessageBox.StandardButton.Yes:
            try:
                if AtendimentoService.remover_atendimento(self.atendimento_selecionado.id):
                    QMessageBox.information(self, "Sucesso", "Atendimento removido com sucesso!")
                    self.carregar_atendimentos()
                    self.atendimento_selecionado = None
            except Exception as e:
                QMessageBox.critical(self, "Erro", f"Falha ao remover atendimento:\n{str(e)}")