from PyQt6 import uic
from PyQt6.QtWidgets import QMainWindow, QMessageBox, QTableWidgetItem
from PyQt6.QtCore import Qt
from Service.UsuarioService import UsuarioService
from Service.LogService import LogService
from utils.Validacao import Validadores


class TelaGerente(QMainWindow):
    def __init__(self, usuario):
        super().__init__()
        # Carrega o arquivo UI diretamente
        uic.loadUi("Telas Veterinário CyberEdux/TelaGerente.ui", self)
        
        self.usuario = usuario
        self.usuario_selecionado = None
        
        
        self.carregar_dados_iniciais()
        
        # Conectar eventos
        self.conectar_eventos()

    
        
    def configurar_tabela_atendentes(self):
        """Configura a tabela de atendentes"""
        colunas = ["ID", "Nome", "Usuário", "Telefone", "Email", "Data Criação"]
        self.tableView_Atendentes.setColumnCount(len(colunas))
        self.tableView_Atendentes.setHorizontalHeaderLabels(colunas)
        self.tableView_Atendentes.setColumnHidden(0, True)  # Oculta a coluna ID
        self.tableView_Atendentes.horizontalHeader().setStretchLastSection(True)
        
    def configurar_tabela_veterinarios(self):
        """Configura a tabela de veterinários"""
        colunas = ["ID", "Nome", "Usuário", "Telefone", "Email", "Data Criação"]
        self.tableView_Veterinarios.setColumnCount(len(colunas))
        self.tableView_Veterinarios.setHorizontalHeaderLabels(colunas)
        self.tableView_Veterinarios.setColumnHidden(0, True)
        self.tableView_Veterinarios.horizontalHeader().setStretchLastSection(True)
        
    def configurar_tabela_logs(self):
        """Configura a tabela de logs"""
        colunas = ["Data/Hora", "Ação", "Tabela", "ID Registro", "Usuário", "Detalhes"]
        self.tableView_LogAtendente.setColumnCount(len(colunas))
        self.tableView_LogAtendente.setHorizontalHeaderLabels(colunas)
        self.tableView_LogAtendente.horizontalHeader().setStretchLastSection(True)

    def carregar_dados_iniciais(self):
        """Carrega os dados iniciais nas tabelas"""
        self.carregar_atendentes()
        self.carregar_veterinarios()
        self.carregar_logs()
        
    def carregar_atendentes(self):
        """Carrega todos os atendentes na tabela"""
        self.tableView_Atendentes.setRowCount(0)
        atendentes = UsuarioService.listar_usuarios_por_perfil(3)
        
        for usuario in atendentes:
            row = self.tableView_Atendentes.rowCount()
            self.tableView_Atendentes.insertRow(row)
            
            self.tableView_Atendentes.setItem(row, 0, QTableWidgetItem(str(usuario.getId())))
            self.tableView_Atendentes.setItem(row, 1, QTableWidgetItem(usuario.getNome()))
            self.tableView_Atendentes.setItem(row, 2, QTableWidgetItem(usuario.getUsername()))
            self.tableView_Atendentes.setItem(row, 3, QTableWidgetItem(usuario.getTelefone() or ""))
            self.tableView_Atendentes.setItem(row, 4, QTableWidgetItem(usuario.getEmail() or ""))
            self.tableView_Atendentes.setItem(row, 5, QTableWidgetItem(usuario.getDataCriacao()))

    def carregar_veterinarios(self):
        """Carrega todos os veterinários na tabela"""
        self.tableView_Veterinarios.setRowCount(0)
        veterinarios = UsuarioService.listar_usuarios_por_perfil(2)
        
        for usuario in veterinarios:
            row = self.tableView_Veterinarios.rowCount()
            self.tableView_Veterinarios.insertRow(row)
            
            self.tableView_Veterinarios.setItem(row, 0, QTableWidgetItem(str(usuario.getId())))
            self.tableView_Veterinarios.setItem(row, 1, QTableWidgetItem(usuario.getNome()))
            self.tableView_Veterinarios.setItem(row, 2, QTableWidgetItem(usuario.getUsername()))
            self.tableView_Veterinarios.setItem(row, 3, QTableWidgetItem(usuario.getTelefone() or ""))
            self.tableView_Veterinarios.setItem(row, 4, QTableWidgetItem(usuario.getEmail() or ""))
            self.tableView_Veterinarios.setItem(row, 5, QTableWidgetItem(usuario.getDataCriacao()))

    def carregar_logs(self):
        """Carrega os logs do sistema"""
        self.tableView_LogAtendente.setRowCount(0)
        logs = LogService.obter_logs()
        
        for log in logs:
            row = self.tableView_LogAtendente.rowCount()
            self.tableView_LogAtendente.insertRow(row)
            
            self.tableView_LogAtendente.setItem(row, 0, QTableWidgetItem(log['data_hora']))
            self.tableView_LogAtendente.setItem(row, 1, QTableWidgetItem(log['acao']))
            self.tableView_LogAtendente.setItem(row, 2, QTableWidgetItem(log['tabela_afetada']))
            self.tableView_LogAtendente.setItem(row, 3, QTableWidgetItem(str(log['id_registro']) if log['id_registro'] else ""))
            self.tableView_LogAtendente.setItem(row, 4, QTableWidgetItem(log['usuario']))
            self.tableView_LogAtendente.setItem(row, 5, QTableWidgetItem(log['detalhes'] or ""))

    def conectar_eventos(self):
        """Conecta todos os eventos da interface"""
        # Aba Atendentes
        self.tableView_Atendentes.itemSelectionChanged.connect(self.selecionar_atendente)
        self.pushButton_SalvarAtendente.clicked.connect(self.salvar_atendente)
        self.pushButton_EditarAtendente.clicked.connect(self.editar_atendente)
        self.btn_remover_atendepushButton_RemoverAtendentente.clicked.connect(self.remover_atendente)
        
        # Aba Veterinários
        self.tableView_Veterinarios.itemSelectionChanged.connect(self.selecionar_veterinario)
        self.pushButton_SalvarVet.clicked.connect(self.salvar_veterinario)
        self.pushButton_EditarVet.clicked.connect(self.editar_veterinario)
        self.pushButton_RemoverVet.clicked.connect(self.remover_veterinario)
        
        # Aba Logs
        self.btn_atualizar_logs.clicked.connect(self.carregar_logs)

    # Métodos da aba Atendentes
    def selecionar_atendente(self):
        """Seleciona um atendente da tabela"""
        selected = self.tableView_Atendentes.selectedItems()
        if selected:
            usuario_id = int(self.tableView_Atendentes.item(selected[0].row(), 0).text())
            self.usuario_selecionado = UsuarioService.buscar_usuario_por_id(usuario_id)
            self.preencher_formulario_atendente()
            
    def preencher_formulario_atendente(self):
        """Preenche o formulário com os dados do atendente selecionado"""
        if self.usuario_selecionado:
            self.input_nome_atendente.setText(self.usuario_selecionado.getNome())
            self.input_usuario_atendente.setText(self.usuario_selecionado.getUsername())
            self.input_telefone_atendente.setText(self.usuario_selecionado.getTelefone() or "")
            self.input_email_atendente.setText(self.usuario_selecionado.getEmail() or "")
            self.check_ativo_atendente.setChecked(True)  # Supondo campo ativo/inativo

    def salvar_atendente(self):
        """Salva um novo atendente ou atualiza um existente"""
        nome = self.input_nome_atendente.text().strip()
        username = self.input_usuario_atendente.text().strip()
        telefone = self.input_telefone_atendente.text().strip()
        email = self.input_email_atendente.text().strip()
        senha = self.input_senha_atendente.text()  # Senha pode ser vazia para edição
        
        if not nome or not username:
            QMessageBox.warning(self, "Atenção", "Preencha pelo menos nome e usuário!")
            return
            
        if email and not Validadores.validar_email(email):
            QMessageBox.warning(self, "Email Inválido", "O email informado não é válido.")
            return
            
        if self.usuario_selecionado:
            # Edição de atendente existente
            dados = {
                "nome": nome,
                "username": username,
                "telefone": telefone,
                "email": email
            }
            
            # Se foi informada uma nova senha
            if senha:
                dados["senha"] = senha
                
            if UsuarioService.atualizar_usuario(self.usuario_selecionado.getId(), dados, self.usuario.getId()):
                QMessageBox.information(self, "Sucesso", "Atendente atualizado com sucesso!")
                self.carregar_atendentes()
                self.limpar_formulario_atendente()
        else:
            # Cadastro de novo atendente
            if not senha:
                QMessageBox.warning(self, "Atenção", "Para novo usuário, informe uma senha!")
                return
                
            usuario = UsuarioService.criar_usuario(
                username=username,
                senha=senha,
                nome=nome,
                telefone=telefone,
                email=email,
                perfil=3,
                id_usuario_criador=self.usuario.getId()
            )
            
            if usuario:
                QMessageBox.information(self, "Sucesso", "Atendente cadastrado com sucesso!")
                self.carregar_atendentes()
                self.limpar_formulario_atendente()
    def editar_atendente(self):
        """Habilita a edição do atendente selecionado"""
        if not self.usuario_selecionado:
            QMessageBox.warning(self, "Atenção", "Selecione um atendente primeiro!")
            return
            
        self.input_nome_atendente.setEnabled(True)
        self.input_usuario_atendente.setEnabled(True)
        self.input_telefone_atendente.setEnabled(True)
        self.input_email_atendente.setEnabled(True)
        self.input_senha_atendente.setEnabled(True)
        self.check_ativo_atendente.setEnabled(True)
        
        self.pushButton_SalvarAtendente.setEnabled(True)
        self.pushButton_EditarAtendente.setEnabled(False)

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
                self.limpar_formulario_atendente()

    def limpar_formulario_atendente(self):
        """Limpa o formulário de atendentes"""
        self.usuario_selecionado = None
        self.input_nome_atendente.clear()
        self.input_usuario_atendente.clear()
        self.input_telefone_atendente.clear()
        self.input_email_atendente.clear()
        self.input_senha_atendente.clear()
        self.check_ativo_atendente.setChecked(True)
        
        self.input_nome_atendente.setEnabled(False)
        self.input_usuario_atendente.setEnabled(False)
        self.input_telefone_atendente.setEnabled(False)
        self.input_email_atendente.setEnabled(False)
        self.input_senha_atendente.setEnabled(False)
        self.check_ativo_atendente.setEnabled(False)
        
        self.pushButton_SalvarAtendente.setEnabled(False)
        self.pushButton_EditarAtendente.setEnabled(True)

    def carregar_atendentes(self):
        """Carrega a lista de atendentes na tabela"""
        atendentes = UsuarioService.listar_usuarios_por_perfil(3)  # Assumindo que perfil 3 é atendente
        
        self.tableView_Atendentes.setRowCount(0)
        
        for atendente in atendentes:
            row = self.tableView_Atendentes.rowCount()
            self.tableView_Atendentes.insertRow(row)
            
            self.tableView_Atendentes.setItem(row, 0, QTableWidgetItem(str(atendente.getId())))
            self.tableView_Atendentes.setItem(row, 1, QTableWidgetItem(atendente.getNome()))
            self.tableView_Atendentes.setItem(row, 2, QTableWidgetItem(atendente.getUsername()))
            self.tableView_Atendentes.setItem(row, 3, QTableWidgetItem(atendente.getEmail() or ""))
            self.tableView_Atendentes.setItem(row, 4, QTableWidgetItem(atendente.getTelefone() or ""))
            self.tableView_Atendentes.setItem(row, 5, QTableWidgetItem("Ativo" if atendente.getAtivo() else "Inativo"))

    # Métodos da aba Veterinários
    def selecionar_veterinario(self):
        """Seleciona um veterinário da tabela"""
        selected = self.tableView_Veterinarios.selectedItems()
        if selected:
            usuario_id = int(self.tableView_Veterinarios.item(selected[0].row(), 0).text())
            self.veterinario_selecionado = UsuarioService.buscar_usuario_por_id(usuario_id)
            self.preencher_formulario_veterinario()

    def preencher_formulario_veterinario(self):
        """Preenche o formulário com os dados do veterinário selecionado"""
        if self.veterinario_selecionado:
            self.input_nome_vet.setText(self.veterinario_selecionado.getNome())
            self.input_usuario_vet.setText(self.veterinario_selecionado.getUsername())
            self.input_telefone_vet.setText(self.veterinario_selecionado.getTelefone() or "")
            self.input_email_vet.setText(self.veterinario_selecionado.getEmail() or "")
            self.input_crmv_vet.setText(self.veterinario_selecionado.getCrmv() or "")
            self.check_ativo_vet.setChecked(self.veterinario_selecionado.getAtivo())

    def salvar_veterinario(self):
        """Salva um novo veterinário ou atualiza um existente"""
        nome = self.input_nome_vet.text().strip()
        username = self.input_usuario_vet.text().strip()
        telefone = self.input_telefone_vet.text().strip()
        email = self.input_email_vet.text().strip()
        crmv = self.input_crmv_vet.text().strip()
        senha = self.input_senha_vet.text()  # Senha pode ser vazia para edição
        
        if not nome or not username or not crmv:
            QMessageBox.warning(self, "Atenção", "Preencha pelo menos nome, usuário e CRMV!")
            return
            
        if email and not Validadores.validar_email(email):
            QMessageBox.warning(self, "Email Inválido", "O email informado não é válido.")
            return
            
        if self.veterinario_selecionado:
            # Edição de veterinário existente
            dados = {
                "nome": nome,
                "username": username,
                "telefone": telefone,
                "email": email,
                "crmv": crmv
            }
            
            # Se foi informada uma nova senha
            if senha:
                dados["senha"] = senha
                
            if UsuarioService.atualizar_usuario(self.veterinario_selecionado.getId(), dados, self.usuario.getId()):
                QMessageBox.information(self, "Sucesso", "Veterinário atualizado com sucesso!")
                self.carregar_veterinarios()
                self.limpar_formulario_veterinario()
        else:
            # Cadastro de novo veterinário
            if not senha:
                QMessageBox.warning(self, "Atenção", "Para novo usuário, informe uma senha!")
                return
                
            usuario = UsuarioService.criar_usuario(
                username=username,
                senha=senha,
                nome=nome,
                telefone=telefone,
                email=email,
                perfil=2,  # Assumindo que perfil 2 é veterinário
                id_usuario_criador=self.usuario.getId(),
                crmv=crmv
            )
            
            if usuario:
                QMessageBox.information(self, "Sucesso", "Veterinário cadastrado com sucesso!")
                self.carregar_veterinarios()
                self.limpar_formulario_veterinario()

    def editar_veterinario(self):
        """Habilita a edição do veterinário selecionado"""
        if not self.veterinario_selecionado:
            QMessageBox.warning(self, "Atenção", "Selecione um veterinário primeiro!")
            return
            
        self.input_nome_vet.setEnabled(True)
        self.input_usuario_vet.setEnabled(True)
        self.input_telefone_vet.setEnabled(True)
        self.input_email_vet.setEnabled(True)
        self.input_crmv_vet.setEnabled(True)
        self.input_senha_vet.setEnabled(True)
        self.check_ativo_vet.setEnabled(True)
        
        self.pushButton_SalvarVet.setEnabled(True)
        self.pushButton_EditarVet.setEnabled(False)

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
                self.limpar_formulario_veterinario()

    def limpar_formulario_veterinario(self):
        """Limpa o formulário de veterinários"""
        self.veterinario_selecionado = None
        self.input_nome_vet.clear()
        self.input_usuario_vet.clear()
        self.input_telefone_vet.clear()
        self.input_email_vet.clear()
        self.input_crmv_vet.clear()
        self.input_senha_vet.clear()
        self.check_ativo_vet.setChecked(True)
        
        self.input_nome_vet.setEnabled(False)
        self.input_usuario_vet.setEnabled(False)
        self.input_telefone_vet.setEnabled(False)
        self.input_email_vet.setEnabled(False)
        self.input_crmv_vet.setEnabled(False)
        self.input_senha_vet.setEnabled(False)
        self.check_ativo_vet.setEnabled(False)
        
        self.pushButton_SalvarVet.setEnabled(False)
        self.pushButton_EditarVet.setEnabled(True)

    def carregar_veterinarios(self):
        """Carrega a lista de veterinários na tabela"""
        veterinarios = UsuarioService.listar_usuarios_por_perfil(2)  # Assumindo que perfil 2 é veterinário
        
        self.tableView_Veterinarios.setRowCount(0)
        
        for veterinario in veterinarios:
            row = self.tableView_Veterinarios.rowCount()
            self.tableView_Veterinarios.insertRow(row)
            
            self.tableView_Veterinarios.setItem(row, 0, QTableWidgetItem(str(veterinario.getId())))
            self.tableView_Veterinarios.setItem(row, 1, QTableWidgetItem(veterinario.getNome()))
            self.tableView_Veterinarios.setItem(row, 2, QTableWidgetItem(veterinario.getUsername()))
            self.tableView_Veterinarios.setItem(row, 3, QTableWidgetItem(veterinario.getCrmv() or ""))
            self.tableView_Veterinarios.setItem(row, 4, QTableWidgetItem(veterinario.getEmail() or ""))
            self.tableView_Veterinarios.setItem(row, 5, QTableWidgetItem("Ativo" if veterinario.getAtivo() else "Inativo"))

    # Métodos da aba Logs
    def carregar_logs(self):
        """Carrega os logs do sistema"""
        logs = LogService.listar_logs()
        
        self.tableView_Logs.setRowCount(0)
        
        for log in logs:
            row = self.tableView_Logs.rowCount()
            self.tableView_Logs.insertRow(row)
            
            self.tableView_Logs.setItem(row, 0, QTableWidgetItem(log.getDataHora().strftime("%d/%m/%Y %H:%M")))
            self.tableView_Logs.setItem(row, 1, QTableWidgetItem(log.getAcao()))
            self.tableView_Logs.setItem(row, 2, QTableWidgetItem(log.getTabelaAfetada()))
            self.tableView_Logs.setItem(row, 3, QTableWidgetItem(str(log.getIdUsuario())))
            self.tableView_Logs.setItem(row, 4, QTableWidgetItem(log.getDetalhes()))