from Persistencia.Entidades.Tutor import Tutor
from Service.LogService import LogService
from utils.Validacao import Validadores
from PyQt6.QtWidgets import QMessageBox

class TutorService:
    @staticmethod
    def cadastrar_tutor(nome, cpf, telefone, email, id_usuario):
        """Cadastra um novo tutor após validar os dados"""
        if not Validadores.validar_cpf(cpf):
            QMessageBox.warning(None, "CPF Inválido", "O CPF informado não é válido.")
            return None
            
        if email and not Validadores.validar_email(email):
            QMessageBox.warning(None, "Email Inválido", "O email informado não é válido.")
            return None
            
        tutor = Tutor(
            id=None,
            nome=nome,
            telefone=telefone,
            email=email,
            cpf=cpf,
            data_cadastro=None  # Será definido no DAO
        )
        
        if Tutor.cadastrar(tutor):
            LogService.registrar(
                acao="CADASTRO",
                tabela_afetada="TUTOR",
                id_registro=tutor.getId(),
                id_usuario=id_usuario,
                detalhes=f"Cadastro do tutor {tutor.getNome()}"
            )
            return tutor
        return None

    @staticmethod
    def buscar_tutor_por_cpf(cpf):
        """Busca um tutor pelo CPF"""
        return Tutor.buscar_por_cpf(cpf)

    @staticmethod
    def atualizar_tutor(id_tutor, nome, telefone, email, id_usuario):
        """Atualiza os dados de um tutor"""
        tutor = Tutor.buscar_por_id(id_tutor)
        if not tutor:
            QMessageBox.warning(None, "Erro", "Tutor não encontrado!")
            return False
            
        tutor.setNome(nome)
        tutor.setTelefone(telefone)
        tutor.setEmail(email)
        
        if Tutor.atualizar(tutor):
            LogService.registrar(
                acao="ATUALIZACAO",
                tabela_afetada="TUTOR",
                id_registro=tutor.getId(),
                id_usuario=id_usuario,
                detalhes=f"Atualização dos dados do tutor {tutor.getNome()}"
            )
            return True
        return False

    @staticmethod
    def remover_tutor(id_tutor, id_usuario):
        """Remove um tutor se não tiver pets vinculados"""
        tutor = Tutor.buscar_por_id(id_tutor)
        if not tutor:
            QMessageBox.warning(None, "Erro", "Tutor não encontrado!")
            return False
            
        if Tutor.remover(id_tutor):
            LogService.registrar(
                acao="REMOCAO",
                tabela_afetada="TUTOR",
                id_registro=id_tutor,
                id_usuario=id_usuario,
                detalhes=f"Remoção do tutor {tutor.getNome()}"
            )
            return True
        return False

    @staticmethod
    def listar_tutores():
        """Lista todos os tutores cadastrados"""
        return Tutor.listar_todos()