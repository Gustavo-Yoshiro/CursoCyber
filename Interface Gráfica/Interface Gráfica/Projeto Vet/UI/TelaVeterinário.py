from PyQt6 import uic
from PyQt6.QtWidgets import QMainWindow, QMessageBox, QTableWidgetItem
from PyQt6.QtCore import Qt, QDate
from Service.AtendimentoService import AtendimentoService
from Service.PetService import PetService
from Service.TutorService import TutorService

class TelaVeterinario(QMainWindow):
    def __init__(self, usuario):
        super().__init__()
        # Carrega o arquivo UI diretamente
        uic.loadUi("ui/TelaVeterinario.ui", self)
        
        self.usuario = usuario
        self.consulta_selecionada = None
        
        # Configurações iniciais
        self.setWindowTitle(f"Veterinário - {usuario.getNome()}")
        self.configurar_interface()
        self.carregar_dados_iniciais()
        
        # Conectar eventos
        self.conectar_eventos()

    def configurar_interface(self):
        """Configura os elementos da interface"""
        # Configurar tabela de consultas
        colunas = ["ID", "Data", "Hora", "Pet", "Tutor", "Descrição", "Diagnóstico"]
        self.tabela_consultas.setColumnCount(len(colunas))
        self.tabela_consultas.setHorizontalHeaderLabels(colunas)
        self.tabela_consultas.setColumnHidden(0, True)  # Oculta a coluna ID
        self.tabela_consultas.horizontalHeader().setStretchLastSection(True)
        
        # Configurar data padrão (hoje)
        self.input_data.setDate(QDate.currentDate())
        
        # Configurar campo de diagnóstico
        self.input_diagnostico.setPlaceholderText("Digite o diagnóstico aqui...")

    def carregar_dados_iniciais(self):
        """Carrega os dados iniciais na tabela"""
        self.carregar_consultas()

    def carregar_consultas(self, data=None):
        """Carrega as consultas na tabela"""
        self.tabela_consultas.setRowCount(0)
        
        # Se não foi especificada uma data, usa a data atual
        if data is None:
            data = self.input_data.date().toString("yyyy-MM-dd")
        
        consultas = AtendimentoService.listar_consultas_por_veterinario(
            self.usuario.getId(), 
            data
        )
        
        for consulta in consultas:
            pet = PetService.buscar_pet_por_id(consulta.getIdPet())
            tutor = TutorService.buscar_tutor_por_id(pet.getIdTutor()) if pet else None
            
            row = self.tabela_consultas.rowCount()
            self.tabela_consultas.insertRow(row)
            
            self.tabela_consultas.setItem(row, 0, QTableWidgetItem(str(consulta.getId())))
            self.tabela_consultas.setItem(row, 1, QTableWidgetItem(consulta.getData()))
            self.tabela_consultas.setItem(row, 2, QTableWidgetItem(consulta.getHora()))
            self.tabela_consultas.setItem(row, 3, QTableWidgetItem(pet.getNome() if pet else "Desconhecido"))
            self.tabela_consultas.setItem(row, 4, QTableWidgetItem(tutor.getNome() if tutor else "Desconhecido"))
            self.tabela_consultas.setItem(row, 5, QTableWidgetItem(consulta.getDescricao() or ""))
            self.tabela_consultas.setItem(row, 6, QTableWidgetItem(consulta.getDiagnostico() or ""))

    def conectar_eventos(self):
        """Conecta todos os eventos da interface"""
        self.btn_atualizar.clicked.connect(lambda: self.carregar_consultas())
        self.input_data.dateChanged.connect(self.atualizar_data)
        self.tabela_consultas.itemSelectionChanged.connect(self.selecionar_consulta)
        self.btn_dar_diagnostico.clicked.connect(self.registrar_diagnostico)
        self.btn_remover.clicked.connect(self.remover_consulta)

    def atualizar_data(self):
        """Atualiza as consultas quando a data é alterada"""
        data = self.input_data.date().toString("yyyy-MM-dd")
        self.carregar_consultas(data)

    def selecionar_consulta(self):
        """Seleciona uma consulta da tabela"""
        selected = self.tabela_consultas.selectedItems()
        if selected:
            consulta_id = int(self.tabela_consultas.item(selected[0].row(), 0).text())
            self.consulta_selecionada = AtendimentoService.buscar_atendimento_por_id(consulta_id)
            self.preencher_dados_consulta()

    def preencher_dados_consulta(self):
        """Preenche os campos com os dados da consulta selecionada"""
        if self.consulta_selecionada:
            pet = PetService.buscar_pet_por_id(self.consulta_selecionada.getIdPet())
            tutor = TutorService.buscar_tutor_por_id(pet.getIdTutor()) if pet else None
            
            self.label_pet.setText(f"Pet: {pet.getNome()}" if pet else "Pet: Desconhecido")
            self.label_tutor.setText(f"Tutor: {tutor.getNome()}" if tutor else "Tutor: Desconhecido")
            self.label_data.setText(f"Data: {self.consulta_selecionada.getData()} {self.consulta_selecionada.getHora()}")
            self.text_descricao.setPlainText(self.consulta_selecionada.getDescricao() or "")
            self.input_diagnostico.setPlainText(self.consulta_selecionada.getDiagnostico() or "")

    def registrar_diagnostico(self):
        """Registra ou atualiza um diagnóstico para a consulta selecionada"""
        if not self.consulta_selecionada:
            QMessageBox.warning(self, "Atenção", "Selecione uma consulta primeiro!")
            return
            
        diagnostico = self.input_diagnostico.toPlainText().strip()
        
        if not diagnostico:
            QMessageBox.warning(self, "Atenção", "O diagnóstico não pode estar vazio!")
            return
            
        if AtendimentoService.registrar_diagnostico(
            self.consulta_selecionada.getId(),
            diagnostico,
            self.usuario.getId()
        ):
            QMessageBox.information(self, "Sucesso", "Diagnóstico registrado com sucesso!")
            self.carregar_consultas()
        else:
            QMessageBox.warning(self, "Erro", "Não foi possível registrar o diagnóstico!")

    def remover_consulta(self):
        """Remove uma consulta selecionada"""
        if not self.consulta_selecionada:
            QMessageBox.warning(self, "Atenção", "Selecione uma consulta primeiro!")
            return
            
        if self.consulta_selecionada.getDiagnostico():
            QMessageBox.warning(self, "Atenção", "Não é possível remover consultas com diagnóstico!")
            return
            
        resposta = QMessageBox.question(
            self,
            "Confirmar Remoção",
            "Tem certeza que deseja remover esta consulta?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if resposta == QMessageBox.StandardButton.Yes:
            if AtendimentoService.remover_atendimento(self.consulta_selecionada.getId(), self.usuario.getId()):
                QMessageBox.information(self, "Sucesso", "Consulta removida com sucesso!")
                self.carregar_consultas()
                self.limpar_campos()
            else:
                QMessageBox.warning(self, "Erro", "Não foi possível remover a consulta!")

    def limpar_campos(self):
        """Limpa todos os campos de informação"""
        self.label_pet.setText("Pet: Nenhum selecionado")
        self.label_tutor.setText("Tutor: Nenhum selecionado")
        self.label_data.setText("Data: Nenhuma selecionada")
        self.text_descricao.clear()
        self.input_diagnostico.clear()
        self.consulta_selecionada = None
