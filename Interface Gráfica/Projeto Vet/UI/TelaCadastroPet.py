from PyQt6.QtWidgets import QDialog, QMessageBox, QComboBox
from PyQt6.uic import loadUi
from PyQt6.QtCore import pyqtSignal, QDate
from Service.PetService import PetService
from Service.TutorService import TutorService

class CadastroPetWindow(QDialog):
    pet_salvo = pyqtSignal()

    def __init__(self, usuario_logado, dados_pet=None, parent=None):
        super().__init__(parent)
        loadUi("Telas Veterinário CyberEdux/TelaCadastroPetAtendente.ui", self)
        
        self.usuario = usuario_logado
        self.dados = dados_pet
        self.pet_service = PetService()
        
        # Configurações iniciais
        self.setWindowTitle("Editar Pet" if self.dados else "Cadastrar Novo Pet")
        self.setMinimumSize(500, 600)
        
        # Configura componentes
        self.configurar_combobox_sexo()
        self.configurar_peso()
        self.configurar_data()
        self.carregar_tutores()
        
        # Conectar sinais
        self.btn_cadastrar.clicked.connect(self.salvar_pet)
        self.btn_cancelar.clicked.connect(self.close)
        
        # Se for edição, preenche os dados
        if self.dados:
            self.preencher_formulario()

    def configurar_combobox_sexo(self):
        """Configura o combobox para seleção de sexo"""
        self.combo_sexo.clear()
        self.combo_sexo.addItem("Selecione o sexo", None)
        self.combo_sexo.addItem("Masculino", "M")
        self.combo_sexo.addItem("Feminino", "F")

    def configurar_peso(self):
        """Configura o spinbox para peso"""
        self.spin_peso.setDecimals(2)
        self.spin_peso.setRange(0.01, 999.99)
        self.spin_peso.setSuffix(" kg")
        self.spin_peso.setValue(5.0)  # Valor padrão

    def configurar_data(self):
        """Configura o date edit para data de nascimento"""
        self.date_nascimento.setDisplayFormat("dd/MM/yyyy")
        self.date_nascimento.setDate(QDate.currentDate())
        self.date_nascimento.setCalendarPopup(True)
        self.date_nascimento.setMaximumDate(QDate.currentDate())

    def carregar_tutores(self):
        """Carrega os tutores no combobox"""
        try:
            self.combo_tutor.clear()
            tutores = TutorService.listar_todos()
            self.combo_tutor.addItem("Selecione o tutor", None)
            
            for tutor in tutores:
                self.combo_tutor.addItem(f"{tutor.nome} (ID: {tutor.id})", tutor.id)
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Falha ao carregar tutores:\n{str(e)}")

    def preencher_formulario(self):
        """Preenche os campos com dados existentes para edição"""
        try:
            self.input_nome.setText(self.dados.get('nome', ''))
            self.input_especie.setText(self.dados.get('especie', ''))
            self.input_raca.setText(self.dados.get('raca', ''))
            self.input_cor.setText(self.dados.get('cor', ''))
            
            # Configura sexo
            sexo = self.dados.get('sexo')
            if sexo:
                index = self.combo_sexo.findData(sexo)
                if index >= 0:
                    self.combo_sexo.setCurrentIndex(index)
            
            # Configura data de nascimento
            data_nasc = self.dados.get('data_nascimento')
            if data_nasc:
                self.date_nascimento.setDate(QDate.fromString(data_nasc, "yyyy-MM-dd"))
            
            # Configura peso
            peso = self.dados.get('peso', 0.0)
            self.spin_peso.setValue(float(peso) if peso else 0.0)
            
            # Configura castrado
            castrado = self.dados.get('castrado', False)
            self.check_castrado.setChecked(bool(castrado))
            
            # Configura tutor
            tutor_id = self.dados.get('tutor_id')
            if tutor_id:
                index = self.combo_tutor.findData(tutor_id)
                if index >= 0:
                    self.combo_tutor.setCurrentIndex(index)
        except Exception as e:
            QMessageBox.warning(self, "Aviso", f"Erro ao preencher formulário:\n{str(e)}")

    def validar_campos(self):
        """Valida os campos do formulário"""
        erros = []
        
        if not self.input_nome.text().strip():
            erros.append("O nome do pet é obrigatório")
            
        if not self.input_especie.text().strip():
            erros.append("A espécie é obrigatória")
            
        if not self.combo_sexo.currentData():
            erros.append("Selecione o sexo do pet")
            
        if not self.combo_tutor.currentData():
            erros.append("Selecione o tutor do pet")
            
        # Validação adicional para peso
        if self.spin_peso.value() <= 0:
            erros.append("O peso deve ser maior que zero")
            
        return erros

    def salvar_pet(self):
        """Valida e salva os dados do pet"""
        erros = self.validar_campos()
        if erros:
            QMessageBox.warning(self, "Atenção", "Corrija os seguintes campos:\n\n• " + "\n• ".join(erros))
            return
            
        try:
            dados = {
                'nome': self.input_nome.text().strip(),
                'especie': self.input_especie.text().strip(),
                'raca': self.input_raca.text().strip(),
                'sexo': self.combo_sexo.currentData(),
                'cor': self.input_cor.text().strip(),
                'data_nascimento': self.date_nascimento.date().toString("yyyy-MM-dd"),
                'peso': round(self.spin_peso.value(), 2),
                'castrado': self.check_castrado.isChecked(),
                'tutor_id': self.combo_tutor.currentData()
            }
            
            if self.dados and 'id' in self.dados:  # Modo edição
                sucesso = self.pet_service.atualizar_pet(
                    pet_id=self.dados['id'],
                    id_usuario_logado=self.usuario.getId(),
                    **dados
                )
                msg = "Pet atualizado com sucesso!" if sucesso else "Falha ao atualizar pet"
            else:  # Modo cadastro
                pet_id = self.pet_service.criar_pet(
                    id_usuario_logado=self.usuario.getId(),
                    **dados
                )
                msg = "Pet cadastrado com sucesso!" if pet_id else "Falha ao cadastrar pet"
                
            if 'sucesso' in locals() and sucesso or 'pet_id' in locals() and pet_id:
                QMessageBox.information(self, "Sucesso", msg)
                self.pet_salvo.emit()
                self.close()
            else:
                QMessageBox.warning(self, "Aviso", msg)
            
        except Exception as e:
            QMessageBox.critical(self, "Erro", f"Falha ao salvar pet:\n{str(e)}")