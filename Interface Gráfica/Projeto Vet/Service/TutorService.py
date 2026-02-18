from typing import Optional, List
from Persistencia.Entidades.Tutor import Tutor
from Service.LogService import LogService
from utils.Validacao import Validadores
from PyQt6.QtWidgets import QMessageBox
from Persistencia.Impl.Banco import BancoDeDados

class TutorService:
    @staticmethod
    def _validate_tutor_data(nome: str, cpf: str, genero: str, telefone: str, email: str = None) -> bool:
        if not nome or not cpf or not genero or not telefone:
            QMessageBox.warning(None, "Campos obrigatórios", "Nome, CPF, gênero e telefone são obrigatórios!")
            return False
            
        if not Validadores.validar_cpf(cpf):
            QMessageBox.warning(None, "CPF Inválido", "O CPF informado não é válido.")
            return False
            
        if len(telefone) < 11:
            QMessageBox.warning(None, "Telefone Inválido", "O telefone deve conter pelo menos 11 dígitos.")
            return False
            
        if email and not Validadores.validar_email(email):
            QMessageBox.warning(None, "Email Inválido", "O email informado não é válido.")
            return False
            
        return True

    @staticmethod
    def cadastrar_tutor(nome: str, cpf: str, genero: str, telefone: str, 
                       email: str = None, endereco: str = None, id_usuario_logado: int = None) -> Optional[Tutor]:
        if not TutorService._validate_tutor_data(nome, cpf, genero, telefone, email):
            return None

        if TutorService.buscar_tutor_por_cpf(cpf):
            QMessageBox.warning(None, "CPF Existente", "Já existe um tutor cadastrado com este CPF!")
            return None
            
        tutor = Tutor(
            id=None,
            nome=nome,
            CPF=cpf,
            telefone=telefone,
            email=email if email else "",
            genero=genero,
            data_cadastro=None,
            endereco=endereco
        )
        
        if not Tutor.cadastrar(tutor):
            QMessageBox.warning(None, "Erro", "Falha ao cadastrar tutor no banco de dados.")
            return None

        LogService.registrar(
            acao="CADASTRO",
            tabela_afetada="TUTORES",
            id_registro=tutor.id,
            usuario_id=id_usuario_logado,
            detalhes=f"Cadastro do tutor {tutor.nome} (ID: {tutor.id}, CPF: {tutor.CPF})"
        )
        return tutor

    @staticmethod
    def buscar_tutor_por_id(id_tutor: int) -> Optional[Tutor]:
        return Tutor.buscar_por_id(id_tutor)

    @staticmethod
    def buscar_tutor_por_cpf(cpf: str) -> Optional[Tutor]:
        cpf_limpo = cpf.replace(".", "").replace("-", "")
        return Tutor.buscar_por_cpf(cpf_limpo)

    @staticmethod
    def buscar_tutores_por_nome(nome: str) -> List[Tutor]:
        return Tutor.buscar_por_nome(nome)

    @staticmethod
    def atualizar_tutor(id_tutor: int, nome: str, cpf: str, genero: str, 
                       telefone: str, email: str = None, endereco: str = None, 
                       id_usuario_logado: int = None) -> bool:
        tutor = Tutor.buscar_por_id(id_tutor)
        if not tutor:
            QMessageBox.warning(None, "Erro", "Tutor não encontrado!")
            return False
            
        if not TutorService._validate_tutor_data(nome, cpf, genero, telefone, email):
            return False
            
        if cpf != tutor.CPF and TutorService.buscar_tutor_por_cpf(cpf):
            QMessageBox.warning(None, "CPF Existente", "Já existe outro tutor com este CPF!")
            return False
            
        dados_atualizados = {
            'nome': nome,
            'CPF': cpf,
            'telefone': telefone,
            'email': email if email else "",
            'genero': genero,
            'endereco': endereco
        }
        
        if not Tutor.atualizar(id_tutor, **dados_atualizados):
            QMessageBox.warning(None, "Erro", "Falha ao atualizar tutor no banco de dados.")
            return False

        LogService.registrar(
            acao="ATUALIZACAO",
            tabela_afetada="TUTORES",
            id_registro=id_tutor,
            usuario_id=id_usuario_logado,
            detalhes=f"Atualização dos dados do tutor {nome} (ID: {id_tutor}, CPF: {cpf})"
        )
        return True

    @staticmethod
    def remover_tutor(id_tutor: int, id_usuario_logado: int = None) -> bool:
        tutor = Tutor.buscar_por_id(id_tutor)
        if not tutor:
            QMessageBox.warning(None, "Erro", "Tutor não encontrado!")
            return False
            
        if TutorService._tutor_possui_pets(id_tutor):
            QMessageBox.warning(None, "Erro", "Não é possível remover tutor com pets cadastrados!")
            return False
            
        if not Tutor.remover(id_tutor):
            QMessageBox.warning(None, "Erro", "Falha ao remover tutor no banco de dados.")
            return False

        LogService.registrar(
            acao="REMOCAO",
            tabela_afetada="TUTORES",
            id_registro=id_tutor,
            usuario_id=id_usuario_logado,
            detalhes=f"Remoção do tutor {tutor.nome} (ID: {id_tutor}, CPF: {tutor.CPF})"
        )
        return True

    @staticmethod
    def _tutor_possui_pets(id_tutor: int) -> bool:
        banco = BancoDeDados()
        query = "SELECT COUNT(*) FROM pets WHERE tutor_id = ?"
        resultado = banco.executar_query(query, (id_tutor,), fetchone=True)
        return resultado and resultado[0] > 0

    @staticmethod
    def listar_todos() -> List[Tutor]:
        return Tutor.listar_todos()

    @staticmethod
    def vincular_pet(id_tutor: int, id_pet: int, id_usuario_logado: int = None) -> bool:
        if not Tutor.buscar_por_id(id_tutor):
            QMessageBox.warning(None, "Erro", "Tutor não encontrado!")
            return False
            
        banco = BancoDeDados()
        query = "UPDATE pets SET tutor_id = ? WHERE id = ?"
        
        try:
            banco.executar(query, (id_tutor, id_pet))
            LogService.registrar(
                acao="VINCULO_PET",
                tabela_afetada="PETS",
                id_registro=id_pet,
                usuario_id=id_usuario_logado,
                detalhes=f"Pet ID {id_pet} vinculado ao tutor ID {id_tutor}"
            )
            return True
        except Exception as e:
            QMessageBox.critical(None, "Erro", f"Falha ao vincular pet: {str(e)}")
            return False