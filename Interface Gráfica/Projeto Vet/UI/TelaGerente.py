from PyQt6 import uic
from PyQt6.QtWidgets import QMainWindow, QMessageBox, QTableWidgetItem,QHeaderView
from PyQt6.QtCore import Qt
from Service.UsuarioService import UsuarioService
from Service.LogService import LogService
from utils.Validacao import Validadores


class TelaGerente(QMainWindow):
    def __init__(self, usuario):
        super().__init__()
        uic.loadUi("Telas Veterinário CyberEdux/TelaGerente.ui", self)
        
        self.usuario = usuario
        self.usuario_selecionado = None
        self.veterinario_selecionado = None
        
        self.configurar_tabelas()
        self.carregar_dados_iniciais()
        self.conectar_eventos()

    def configurar_tabelas(self):
        """Configura todas as tabelas da interface"""
        self.configurar_tabela_atendentes()
        self.configurar_tabela_veterinarios()
        self.configurar_tabela_logs()
    
    def configurar_tabela_atendentes(self):
        """Configura a tabela de atendentes"""
        colunas = ["ID", "Nome", "Usuário", "Telefone", "Email", "Status"]
        self.tableWidget_Atendentes.setColumnCount(len(colunas))
        self.tableWidget_Atendentes.setHorizontalHeaderLabels(colunas)
        self.tableWidget_Atendentes.setColumnHidden(0, True)  # Oculta a coluna ID
        self.tableWidget_Atendentes.horizontalHeader().setStretchLastSection(True)
        
    def configurar_tabela_veterinarios(self):
        """Configura a tabela de veterinários"""
        colunas = ["ID", "Nome", "Usuário", "Telefone", "Email", "Status"]
        self.tableWidget_vet.setColumnCount(len(colunas))
        self.tableWidget_vet.setHorizontalHeaderLabels(colunas)
        self.tableWidget_vet.setColumnHidden(0, True)
        self.tableWidget_vet.horizontalHeader().setStretchLastSection(True)
        
    def configurar_tabela_logs(self):
        """Configura a tabela de logs"""
        colunas = ["Data/Hora", "Ação", "Tabela", "ID Registro", "Usuário", "Detalhes"]
        self.tableWidget_log.setColumnCount(len(colunas))
        self.tableWidget_log.setHorizontalHeaderLabels(colunas)
        self.tableWidget_log.horizontalHeader().setStretchLastSection(True)

    def carregar_dados_iniciais(self):
        """Carrega os dados iniciais nas tabelas"""
        self.carregar_atendentes()
        self.carregar_veterinarios()
        self.carregar_logs()
        
    def carregar_atendentes(self):
        """Carrega todos os atendentes na tabela"""
        self.tableWidget_Atendentes.setRowCount(0)
        atendentes = UsuarioService.listar_usuarios_por_perfil(3)  # Perfil 3 = Atendente
        
        for usuario in atendentes:
            print('entrei aqui')
            row = self.tableWidget_Atendentes.rowCount()
            self.tableWidget_Atendentes.insertRow(row)
            
            self.tableWidget_Atendentes.setItem(row, 0, QTableWidgetItem(str(usuario.getId())))
            self.tableWidget_Atendentes.setItem(row, 1, QTableWidgetItem(usuario.getNome()))
            self.tableWidget_Atendentes.setItem(row, 2, QTableWidgetItem(usuario.getUsername()))
            self.tableWidget_Atendentes.setItem(row, 3, QTableWidgetItem(usuario.getTelefone() or ""))
            self.tableWidget_Atendentes.setItem(row, 4, QTableWidgetItem(usuario.getEmail() or ""))
            

    def carregar_veterinarios(self):
        """Carrega todos os veterinários na tabela"""
        self.tableWidget_vet.setRowCount(0)
        veterinarios = UsuarioService.listar_usuarios_por_perfil(2)  # Perfil 2 = Veterinário
        
        for usuario in veterinarios:
            row = self.tableWidget_vet.rowCount()
            self.tableWidget_vet.insertRow(row)
            
            self.tableWidget_vet.setItem(row, 0, QTableWidgetItem(str(usuario.getId())))
            self.tableWidget_vet.setItem(row, 1, QTableWidgetItem(usuario.getNome()))
            self.tableWidget_vet.setItem(row, 2, QTableWidgetItem(usuario.getUsername()))
            self.tableWidget_vet.setItem(row, 3, QTableWidgetItem(usuario.getTelefone() or ""))
            self.tableWidget_vet.setItem(row, 4, QTableWidgetItem(usuario.getEmail() or ""))
            

    def carregar_logs(self):
        """Carrega os logs de atividade do sistema"""
        try:
            from Service.LogService import LogService
            logs = LogService.listar_logs()  # Agora usando o método correto
            
            self.tableWidget_log.setRowCount(0)
            self.tableWidget_log.setColumnCount(4)
            self.tableWidget_log.setHorizontalHeaderLabels(["Data/Hora", "Ação", "Tabela", "Usuário"])
            
            for row, log in enumerate(logs):
                self.tableWidget_log.insertRow(row)
                
                # Formata a data/hora
                data_hora = log.data_hora.strftime('%d/%m/%Y %H:%M')
                
                # Preenche as colunas
                self.tableWidget_log.setItem(row, 0, QTableWidgetItem(data_hora))
                self.tableWidget_log.setItem(row, 1, QTableWidgetItem(log.acao))
                self.tableWidget_log.setItem(row, 2, QTableWidgetItem(log.tabela_afetada))
                
                # Obtém nome do usuário (adicione um método no UsuarioService se necessário)
                usuario_nome = f"ID: {log.usuario_id}"  # Substitua por uma consulta real
                self.tableWidget_log.setItem(row, 3, QTableWidgetItem(usuario_nome))
                
            # Ajustar tamanho das colunas
            header = self.tableWidget_log.horizontalHeader()
            header.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
            header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
            header.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)
            header.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)
            
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Falha ao carregar logs:\n{str(e)}")

    def conectar_eventos(self):
        """Conecta todos os eventos da interface"""
        # Aba Atendentes
        self.tableWidget_Atendentes.itemSelectionChanged.connect(self.selecionar_atendente)
        self.pushButton_AdicionarEditarAtendente.clicked.connect(self.adicionar_editar_atendente)
        self.pushButton_RemoverAtendente.clicked.connect(self.remover_atendente)
        
        # Aba Veterinários
        self.tableWidget_vet.itemSelectionChanged.connect(self.selecionar_veterinario)
        self.pushButton_AdicionarEditarVet.clicked.connect(self.adicionar_editar_veterinario)
        self.pushButton_RemoverVet.clicked.connect(self.remover_veterinario)
        
        # Aba Logs
        self.btn_atualizar_logs.clicked.connect(self.carregar_logs)

    # Métodos da aba Atendentes
    def selecionar_atendente(self):
        """Seleciona um atendente da tabela"""
        selected = self.tableWidget_Atendentes.selectedItems()
        if selected:
            usuario_id = int(self.tableWidget_Atendentes.item(selected[0].row(), 0).text())
            self.usuario_selecionado = UsuarioService.buscar_usuario_por_id(usuario_id)
        else:
            self.usuario_selecionado = None

    def cadastro_atendente_sucesso(self):
        """Atualiza a lista após cadastro/edição"""
        self.carregar_atendentes()
        self.tableWidget_Atendentes.clearSelection()
        self.usuario_selecionado = None

    def remover_atendente(self):
        """Remove o atendente selecionado"""
        if not self.usuario_selecionado:
            QMessageBox.warning(self, "Atenção", "Selecione um atendente primeiro!")
            return
            
        resposta = QMessageBox.question(
            self, 
            "Confirmação", 
            f"Tem certeza que deseja remover o atendente {self.usuario_selecionado.getNome()}?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if resposta == QMessageBox.StandardButton.Yes:
            if UsuarioService.remover_usuario(self.usuario_selecionado.getId(), self.usuario.getId()):
                QMessageBox.information(self, "Sucesso", "Atendente removido com sucesso!")
                self.carregar_atendentes()
                self.usuario_selecionado = None

    # Métodos da aba Veterinários
    def selecionar_veterinario(self):
        """Seleciona um veterinário da tabela"""
        selected = self.tableWidget_vet.selectedItems()
        if selected:
            usuario_id = int(self.tableWidget_vet.item(selected[0].row(), 0).text())
            self.veterinario_selecionado = UsuarioService.buscar_usuario_por_id(usuario_id)
        else:
            self.veterinario_selecionado = None

    def adicionar_editar_atendente(self):
        """Abre a tela de cadastro para adicionar ou editar atendente"""
        from UI.TelaCadastro import TelaCadastro
        
        dados = None
        if self.usuario_selecionado:
            # Prepara dados para edição
            dados = {
                'id': self.usuario_selecionado.getId(),
                'nome': self.usuario_selecionado.getNome(),
                'username': self.usuario_selecionado.getUsername(),
                'telefone': self.usuario_selecionado.getTelefone(),
                'email': self.usuario_selecionado.getEmail(),
            }
        
        # Chamada corrigida com todos os parâmetros obrigatórios
        self.tela_cadastro = TelaCadastro(
            perfil=3,  # Perfil de atendente
            usuario_logado=self.usuario,
            dados_usuario=dados  # Pode ser None para novo cadastro
        )
        self.tela_cadastro.cadastro_sucesso.connect(self.cadastro_atendente_sucesso)
        self.tela_cadastro.show()

    def adicionar_editar_veterinario(self):
        """Abre a tela de cadastro para adicionar ou editar veterinário"""
        from UI.TelaCadastro import TelaCadastro
        
        dados = None
        if self.veterinario_selecionado:
            # Prepara dados para edição
            dados = {
                'id': self.veterinario_selecionado.getId(),
                'nome': self.veterinario_selecionado.getNome(),
                'username': self.veterinario_selecionado.getUsername(),
                'telefone': self.veterinario_selecionado.getTelefone(),
                'email': self.veterinario_selecionado.getEmail(),

            }
        
        # Chamada corrigida com todos os parâmetros obrigatórios
        self.tela_cadastro = TelaCadastro(
            perfil=2,  # Perfil de veterinário
            usuario_logado=self.usuario,
            dados_usuario=dados  # Pode ser None para novo cadastro
        )
        self.tela_cadastro.cadastro_sucesso.connect(self.cadastro_veterinario_sucesso)
        self.tela_cadastro.show()

    def cadastro_veterinario_sucesso(self):
        """Atualiza a lista após cadastro/edição"""
        self.carregar_veterinarios()
        self.tableWidget_vet.clearSelection()
        self.veterinario_selecionado = None

    def remover_veterinario(self):
        """Remove o veterinário selecionado"""
        if not self.veterinario_selecionado:
            QMessageBox.warning(self, "Atenção", "Selecione um veterinário primeiro!")
            return
            
        resposta = QMessageBox.question(
            self, 
            "Confirmação", 
            f"Tem certeza que deseja remover o veterinário {self.veterinario_selecionado.getNome()}?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if resposta == QMessageBox.StandardButton.Yes:
            if UsuarioService.remover_usuario(self.veterinario_selecionado.getId(), self.usuario.getId()):
                QMessageBox.information(self, "Sucesso", "Veterinário removido com sucesso!")
                self.carregar_veterinarios()
                self.veterinario_selecionado = None