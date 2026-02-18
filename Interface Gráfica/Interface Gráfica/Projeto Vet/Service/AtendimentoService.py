from Persistencia.Entidades.Atendimento import Atendimento
from Service.PetService import PetService
from Service.UsuarioService import UsuarioService
from Service.LogService import LogService
from utils.Validacao import Validadores
from PyQt6.QtWidgets import QMessageBox
from datetime import datetime

class AtendimentoService:
    @staticmethod
    def agendar_atendimento(data, hora, descricao, id_pet, id_atendente):
        """Agenda um novo atendimento"""
        if not PetService.buscar_pet_por_id(id_pet):
            QMessageBox.warning(None, "Erro", "Pet não encontrado!")
            return None
            
        if not Validadores.validar_data(data, '%Y-%m-%d'):
            QMessageBox.warning(None, "Erro", "Data inválida!")
            return None
            
        if not Validadores.validar_hora(hora):
            QMessageBox.warning(None, "Erro", "Hora inválida!")
            return None
            
        if Atendimento.existe_atendimento(id_pet, data, hora):
            QMessageBox.warning(None, "Erro", "Já existe um atendimento agendado para este pet no mesmo horário!")
            return None
            
        atendimento = Atendimento(
            id=None,
            data=data,
            hora=hora,
            descricao=descricao,
            id_pet=id_pet,
            id_atendente=id_atendente
        )
        
        if Atendimento.agendar(atendimento):
            LogService.registrar(
                acao="AGENDAMENTO",
                tabela_afetada="ATENDIMENTO",
                id_registro=atendimento.getId(),
                id_usuario=id_atendente,
                detalhes=f"Agendamento para o pet ID {id_pet}"
            )
            return atendimento
        return None

    @staticmethod
    def registrar_diagnostico(id_atendimento, diagnostico, id_veterinario):
        atendimento = Atendimento.buscar_por_id(id_atendimento)
        if not atendimento:
            QMessageBox.warning(None, "Erro", "Atendimento não encontrado!")
            return False
            
        if not UsuarioService.buscar_usuario_por_id(id_veterinario).getPerfil() == "VETERINARIO":
            QMessageBox.warning(None, "Erro", "Apenas veterinários podem registrar diagnósticos!")
            return False
            
        atendimento.setDiagnostico(diagnostico)
        atendimento.setIdVeterinario(id_veterinario)
        
        if Atendimento.registrar_diagnostico(atendimento.getId(), diagnostico, id_veterinario):
            LogService.registrar(
                acao="DIAGNOSTICO",
                tabela_afetada="ATENDIMENTO",
                id_registro=atendimento.getId(),
                id_usuario=id_veterinario,
                detalhes=f"Diagnóstico registrado para atendimento ID {id_atendimento}"
            )
            return True
        return False

    @staticmethod
    def buscar_atendimento_por_id(id_atendimento):
        return Atendimento.buscar_por_id(id_atendimento)

    @staticmethod
    def listar_atendimentos_por_pet(id_pet):
        return Atendimento.buscar_por_pet(id_pet)

    @staticmethod
    def listar_atendimentos_por_data(data):
        return Atendimento.buscar_por_data(data)

    @staticmethod
    def listar_atendimentos_futuros(id_veterinario=None):
        return Atendimento.buscar_proximos(id_veterinario)