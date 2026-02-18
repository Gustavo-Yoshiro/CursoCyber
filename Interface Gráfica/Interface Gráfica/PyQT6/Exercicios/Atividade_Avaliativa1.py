import sys
import os
import json
from PyQt6 import QtWidgets

ARQUIVO_CONTATOS = "contatos.json"

class DialogFormularioContato(QtWidgets.QDialog):
    def __init__(self, contato=None, pai=None):
        super().__init__(pai)
        self.setWindowTitle("Adicionar Contato" if contato is None else "Editar Contato")
        self.contato = contato

        self.editar_nome = QtWidgets.QLineEdit()
        self.editar_telefone = QtWidgets.QLineEdit()
        self.editar_email = QtWidgets.QLineEdit()
        self.combo_tipo = QtWidgets.QComboBox()
        self.combo_tipo.addItems(["Família", "Amigos", "Trabalho", "Outros"])

        if contato:
            self.editar_nome.setText(contato.get("nome", ""))
            self.editar_telefone.setText(contato.get("telefone", ""))
            self.editar_email.setText(contato.get("email", ""))
            tipo = contato.get("tipo", "Outros")
            indice = self.combo_tipo.findText(tipo)
            if indice != -1:
                self.combo_tipo.setCurrentIndex(indice)

        layout_formulario = QtWidgets.QFormLayout()
        layout_formulario.addRow("Nome:", self.editar_nome)
        layout_formulario.addRow("Telefone:", self.editar_telefone)
        layout_formulario.addRow("Email:", self.editar_email)
        layout_formulario.addRow("Tipo:", self.combo_tipo)

        self.botao_salvar = QtWidgets.QPushButton("Salvar")
        self.botao_cancelar = QtWidgets.QPushButton("Cancelar")

        layout_botoes = QtWidgets.QHBoxLayout()
        layout_botoes.addWidget(self.botao_salvar)
        layout_botoes.addWidget(self.botao_cancelar)

        layout_principal = QtWidgets.QVBoxLayout()
        layout_principal.addLayout(layout_formulario)
        layout_principal.addLayout(layout_botoes)
        self.setLayout(layout_principal)

        self.botao_salvar.clicked.connect(self.accept)
        self.botao_cancelar.clicked.connect(self.reject)

    def accept(self):
        if not self.editar_nome.text().strip():
            QtWidgets.QMessageBox.warning(self, "Validação", "O campo Nome não pode ser vazio.")
            return
        super().accept()

    def obter_dados_contato(self):
        return {
            "nome": self.editar_nome.text().strip(),
            "telefone": self.editar_telefone.text().strip(),
            "email": self.editar_email.text().strip(),
            "tipo": self.combo_tipo.currentText()
        }

class GerenciadorContatos(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gerenciador de Contatos")
        self.resize(600, 400)

        self.contatos = []
        self.carregar_contatos()

       
        self.tabela = QtWidgets.QTableWidget()
        self.tabela.setColumnCount(4)
        self.tabela.setHorizontalHeaderLabels(["Nome", "Telefone", "Email", "Tipo"])
        self.tabela.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectionBehavior.SelectRows)
        self.tabela.setEditTriggers(QtWidgets.QAbstractItemView.EditTrigger.NoEditTriggers)

        
        self.buscar_edit = QtWidgets.QLineEdit()
        self.buscar_edit.setPlaceholderText("Buscar pelo nome...")
        self.buscar_edit.textChanged.connect(self.atualizar_tabela)
        self.combo_filtro = QtWidgets.QComboBox()
        self.combo_filtro.addItem("Todos")
        self.combo_filtro.addItems(["Família", "Amigos", "Trabalho", "Outros"])
        self.combo_filtro.currentIndexChanged.connect(self.atualizar_tabela)

        
        self.botao_adicionar = QtWidgets.QPushButton("Adicionar")
        self.botao_editar = QtWidgets.QPushButton("Editar")
        self.botao_excluir = QtWidgets.QPushButton("Excluir")

        self.botao_adicionar.clicked.connect(self.adicionar_contato)
        self.botao_editar.clicked.connect(self.editar_contato)
        self.botao_excluir.clicked.connect(self.excluir_contato)

        
        layout_superior = QtWidgets.QHBoxLayout()
        layout_superior.addWidget(self.buscar_edit)
        layout_superior.addWidget(self.combo_filtro)

        
        layout_inferior = QtWidgets.QHBoxLayout()
        layout_inferior.addWidget(self.botao_adicionar)
        layout_inferior.addWidget(self.botao_editar)
        layout_inferior.addWidget(self.botao_excluir)

        
        widget_central = QtWidgets.QWidget()
        layout_principal = QtWidgets.QVBoxLayout()
        layout_principal.addLayout(layout_superior)
        layout_principal.addWidget(self.tabela)
        layout_principal.addLayout(layout_inferior)
        widget_central.setLayout(layout_principal)
        self.setCentralWidget(widget_central)

        self.atualizar_tabela()

    def adicionar_contato(self):
        dialog = DialogFormularioContato(pai=self)
        if dialog.exec():
            novo_contato = dialog.obter_dados_contato()
            self.contatos.append(novo_contato)
            self.salvar_contatos()
            self.atualizar_tabela()

    def editar_contato(self):
        selecionado = self.tabela.currentRow()
        if selecionado < 0 or selecionado >= len(self.contatos):
            QtWidgets.QMessageBox.information(self, "Editar Contato", "Selecione um contato para editar.")
            return

        contato_atual = self.contatos[selecionado]
        dialog = DialogFormularioContato(contato_atual, pai=self)
        if dialog.exec():
            self.contatos[selecionado] = dialog.obter_dados_contato()
            self.salvar_contatos()
            self.atualizar_tabela()

    def excluir_contato(self):
        selecionado = self.tabela.currentRow()
        if selecionado < 0 or selecionado >= len(self.contatos):
            QtWidgets.QMessageBox.information(self, "Excluir Contato", "Selecione um contato para excluir.")
            return

        resposta = QtWidgets.QMessageBox.question(
            self,
            "Excluir Contato",
            "Tem certeza que deseja excluir?",
            QtWidgets.QMessageBox.StandardButton.Yes | QtWidgets.QMessageBox.StandardButton.No
        )
        if resposta == QtWidgets.QMessageBox.StandardButton.Yes:
            del self.contatos[selecionado]
            self.salvar_contatos()
            self.atualizar_tabela()

    def atualizar_tabela(self):
        termo_busca = self.buscar_edit.text().lower()
        filtro_tipo = self.combo_filtro.currentText()
        contatos_filtrados = []
        for contato in self.contatos:
            if termo_busca and termo_busca not in contato["nome"].lower():
                continue
            if filtro_tipo != "Todos" and contato["tipo"] != filtro_tipo:
                continue
            contatos_filtrados.append(contato)

        self.tabela.setRowCount(len(contatos_filtrados))
        for linha, contato in enumerate(contatos_filtrados):
            self.tabela.setItem(linha, 0, QtWidgets.QTableWidgetItem(contato["nome"]))
            self.tabela.setItem(linha, 1, QtWidgets.QTableWidgetItem(contato["telefone"]))
            self.tabela.setItem(linha, 2, QtWidgets.QTableWidgetItem(contato["email"]))
            self.tabela.setItem(linha, 3, QtWidgets.QTableWidgetItem(contato["tipo"]))

    def carregar_contatos(self):
        if os.path.exists(ARQUIVO_CONTATOS):
            try:
                with open(ARQUIVO_CONTATOS, "r", encoding="utf-8") as arquivo:
                    self.contatos = json.load(arquivo)
            except Exception as e:
                QtWidgets.QMessageBox.warning(self, "Erro", f"Erro ao carregar contatos: {e}")

    def salvar_contatos(self):
        try:
            with open(ARQUIVO_CONTATOS, "w", encoding="utf-8") as arquivo:
                json.dump(self.contatos, arquivo, ensure_ascii=False, indent=4)
        except Exception as e:
            QtWidgets.QMessageBox.warning(self, "Erro", f"Erro ao salvar contatos: {e}")

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    janela = GerenciadorContatos()
    janela.show()
    sys.exit(app.exec())