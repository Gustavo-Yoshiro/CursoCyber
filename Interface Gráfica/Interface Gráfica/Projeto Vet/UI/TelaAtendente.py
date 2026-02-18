from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox, QTableWidgetItem
from PyQt6.QtCore import Qt
from Service.TutorService import TutorService
from Service.PetService import PetService
from Service.AtendimentoService import AtendimentoService
from utils.Validacao import Validadores

class TelaAtendente(QMainWindow):
    def __init__(self, usuario):
        super().__init__()
        # Carrega o arquivo UI diretamente
        uic.loadUi("ui/TelaAtendente.ui", self)
        
        self.usuario = usuario
        self.tutor_selecionado = None
        self.pet_selecionado = None
        
        # Configurações iniciais
        self.setWindowTitle(f"Atendente - {usuario.getNome()}")
        self.configurar_abas()
        self.carregar_dados_iniciais()
        
        # Conectar eventos
        self.conectar_eventos()

    def configurar_abas(self):
        """Configura as abas da interface"""
        self.tabWidget.setCurrentIndex(0)
        
        # Configurar tabelas
        self.configurar_tabela_tutores()
        self.configurar_tabela_pets()
        
    def configurar_tabela_tutores(self):
        """Configura a tabela de tutores"""
        colunas = ["ID", "Nome", "CPF", "Telefone", "Email"]
        self.tabela_tutores.setColumnCount(len(colunas))
        self.tabela_tutores.setHorizontalHeaderLabels(colunas)
        self.tabela_tutores.setColumnHidden(0, True)  # Oculta a coluna ID
        self.tabela_tutores.horizontalHeader().setStretchLastSection(True)
        
    def configurar_tabela_pets(self):
        """Configura a tabela de pets"""
        colunas = ["ID", "Nome", "Espécie", "Raça", "Idade", "Tutor"]
        self.tabela_pets.setColumnCount(len(colunas))
        self.tabela_pets.setHorizontalHeaderLabels(colunas)
        self.tabela_pets.setColumnHidden(0, True)  # Oculta a coluna ID
        self.tabela_pets.horizontalHeader().setStretchLastSection(True)

    def carregar_dados_iniciais(self):
        """Carrega os dados iniciais nas tabelas"""
        self.carregar_tutores()
        self.carregar_pets()
        self.carregar_pets_combobox()  # Para a aba de agendamento

    def carregar_tutores(self):
        """Carrega todos os tutores na tabela"""
        self.tabela_tutores.setRowCount(0)
        tutores = TutorService.listar_tutores()
        
        for tutor in tutores:
            row = self.tabela_tutores.rowCount()
            self.tabela_tutores.insertRow(row)
            
            self.tabela_tutores.setItem(row, 0, QTableWidgetItem(str(tutor.getId())))
            self.tabela_tutores.setItem(row, 1, QTableWidgetItem(tutor.getNome()))
            self.tabela_tutores.setItem(row, 2, QTableWidgetItem(tutor.getCpf()))
            self.tabela_tutores.setItem(row, 3, QTableWidgetItem(tutor.getTelefone()))
            self.tabela_tutores.setItem(row, 4, QTableWidgetItem(tutor.getEmail() or ""))

    def carregar_pets(self):
        """Carrega todos os pets na tabela"""
        self.tabela_pets.setRowCount(0)
        pets = PetService.listar_todos()
        
        for pet in pets:
            tutor = TutorService.buscar_tutor_por_id(pet.getIdTutor())
            row = self.tabela_pets.rowCount()
            self.tabela_pets.insertRow(row)
            
            self.tabela_pets.setItem(row, 0, QTableWidgetItem(str(pet.getId())))
            self.tabela_pets.setItem(row, 1, QTableWidgetItem(pet.getNome()))
            self.tabela_pets.setItem(row, 2, QTableWidgetItem(pet.getEspecie()))
            self.tabela_pets.setItem(row, 3, QTableWidgetItem(pet.getRaca()))
            self.tabela_pets.setItem(row, 4, QTableWidgetItem(str(pet.getIdade()) if pet.getIdade() else QTableWidgetItem("")))
            self.tabela_pets.setItem(row, 5, QTableWidgetItem(tutor.getNome() if tutor else "Desconhecido"))

    def carregar_pets_combobox(self):
        """Carrega os pets no combobox da aba de agendamento"""
        self.combo_pet.clear()
        pets = PetService.listar_todos()
        
        for pet in pets:
            tutor = TutorService.buscar_tutor_por_id(pet.getIdTutor())
            texto = f"{pet.getNome()} ({pet.getEspecie()}) - Tutor: {tutor.getNome()}"
            self.combo_pet.addItem(texto, pet.getId())

    def conectar_eventos(self):
        """Conecta todos os eventos da interface"""
        # Aba Tutores
        self.tabela_tutores.itemSelectionChanged.connect(self.selecionar_tutor)
        self.btn_salvar_tutor.clicked.connect(self.salvar_tutor)
        self.btn_editar_tutor.clicked.connect(self.editar_tutor)
        self.btn_remover_tutor.clicked.connect(self.remover_tutor)
        
        # Aba Pets
        self.tabela_pets.itemSelectionChanged.connect(self.selecionar_pet)
        self.btn_salvar_pet.clicked.connect(self.salvar_pet)
        self.btn_editar_pet.clicked.connect(self.editar_pet)
        self.btn_remover_pet.clicked.connect(self.remover_pet)
        
        # Aba Agendar Consulta
        self.btn_agendar.clicked.connect(self.agendar_consulta)
        self.combo_pet.currentIndexChanged.connect(self.atualizar_info_pet)

    # Métodos da aba Tutores
    def selecionar_tutor(self):
        """Seleciona um tutor da tabela"""
        selected = self.tabela_tutores.selectedItems()
        if selected:
            tutor_id = int(self.tabela_tutores.item(selected[0].row(), 0).text())
            self.tutor_selecionado = TutorService.buscar_tutor_por_id(tutor_id)
            self.preencher_formulario_tutor()

    def preencher_formulario_tutor(self):
        """Preenche o formulário com os dados do tutor selecionado"""
        if self.tutor_selecionado:
            self.input_nome_tutor.setText(self.tutor_selecionado.getNome())
            self.input_cpf_tutor.setText(self.tutor_selecionado.getCpf())
            self.input_telefone_tutor.setText(self.tutor_selecionado.getTelefone())
            self.input_email_tutor.setText(self.tutor_selecionado.getEmail() or "")

    def salvar_tutor(self):
        """Salva um novo tutor ou atualiza um existente"""
        nome = self.input_nome_tutor.text().strip()
        cpf = self.input_cpf_tutor.text().strip()
        telefone = self.input_telefone_tutor.text().strip()
        email = self.input_email_tutor.text().strip()
        
        if not nome or not cpf or not telefone:
            QMessageBox.warning(self, "Atenção", "Preencha todos os campos obrigatórios!")
            return
            
        if not Validadores.validar_cpf(cpf):
            QMessageBox.warning(self, "CPF Inválido", "O CPF informado não é válido.")
            return
            
        if email and not Validadores.validar_email(email):
            QMessageBox.warning(self, "Email Inválido", "O email informado não é válido.")
            return
            
        if self.tutor_selecionado:
            # Edição de tutor existente
            if TutorService.atualizar_tutor(
                self.tutor_selecionado.getId(),
                {
                    "nome": nome,
                    "telefone": telefone,
                    "email": email
                },
                self.usuario.getId()
            ):
                QMessageBox.information(self, "Sucesso", "Tutor atualizado com sucesso!")
                self.carregar_tutores()
                self.limpar_formulario_tutor()
        else:
            # Cadastro de novo tutor
            tutor = TutorService.cadastrar_tutor(
                nome=nome,
                cpf=cpf,
                telefone=telefone,
                email=email,
                id_usuario=self.usuario.getId()
            )
            
            if tutor:
                QMessageBox.information(self, "Sucesso", "Tutor cadastrado com sucesso!")
                self.carregar_tutores()
                self.limpar_formulario_tutor()

    # ... (implementar métodos similares para Pets e Agendamento)

    def agendar_consulta(self):
        """Agenda uma nova consulta"""
        pet_id = self.combo_pet.currentData()
        data = self.input_data_consulta.date().toString("yyyy-MM-dd")
        hora = self.input_hora_consulta.time().toString("HH:mm")
        descricao = self.input_descricao_consulta.toPlainText()
        
        if not pet_id:
            QMessageBox.warning(self, "Atenção", "Selecione um pet!")
            return
            
        if not data or not hora:
            QMessageBox.warning(self, "Atenção", "Informe a data e hora da consulta!")
            return
            
        atendimento = AtendimentoService.agendar_atendimento(
            data=data,
            hora=hora,
            descricao=descricao,
            id_pet=pet_id,
            id_atendente=self.usuario.getId()
        )
        
        if atendimento:
            QMessageBox.information(self, "Sucesso", "Consulta agendada com sucesso!")
            self.input_descricao_consulta.clear()

