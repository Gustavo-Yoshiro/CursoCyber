from Persistencia.Entidades.Pet import Pet
from Service.TutorService import TutorService
from Service.LogService import LogService
from PyQt6.QtWidgets import QMessageBox

class PetService:
    @staticmethod
    def cadastrar_pet(nome, raca, especie, idade, id_tutor, foto_path, id_usuario):
        """Cadastra um novo pet associado a um tutor"""
        if not TutorService.buscar_tutor_por_id(id_tutor):
            QMessageBox.warning(None, "Erro", "Tutor não encontrado!")
            return None
            
        pet = Pet(
            id=None,
            nome=nome,
            raca=raca,
            especie=especie,
            idade=idade,
            id_tutor=id_tutor,
            foto_path=foto_path
        )
        
        if Pet.cadastrar(pet):
            LogService.registrar(
                acao="CADASTRO",
                tabela_afetada="PET",
                id_registro=pet.getId(),
                id_usuario=id_usuario,
                detalhes=f"Cadastro do pet {pet.getNome()}"
            )
            return pet
        return None

    @staticmethod
    def buscar_pet_por_id(id_pet):
        """Busca um pet pelo ID"""
        return Pet.buscar_por_id(id_pet)

    @staticmethod
    def atualizar_pet(id_pet, nome, raca, especie, idade, id_usuario):
        """Atualiza os dados de um pet"""
        pet = Pet.buscar_por_id(id_pet)
        if not pet:
            QMessageBox.warning(None, "Erro", "Pet não encontrado!")
            return False
            
        pet.setNome(nome)
        pet.setRaca(raca)
        pet.setEspecie(especie)
        pet.setIdade(idade)
        
        if Pet.atualizar(pet):
            LogService.registrar(
                acao="ATUALIZACAO",
                tabela_afetada="PET",
                id_registro=pet.getId(),
                id_usuario=id_usuario,
                detalhes=f"Atualização dos dados do pet {pet.getNome()}"
            )
            return True
        return False

    @staticmethod
    def atualizar_foto_pet(id_pet, foto_path, id_usuario):
        """Atualiza a foto de um pet"""
        pet = Pet.buscar_por_id(id_pet)
        if not pet:
            QMessageBox.warning(None, "Erro", "Pet não encontrado!")
            return False
            
        if Pet.atualizar_foto(id_pet, foto_path):
            pet.setFotoPath(foto_path)
            LogService.registrar(
                acao="ATUALIZACAO",
                tabela_afetada="PET",
                id_registro=pet.getId(),
                id_usuario=id_usuario,
                detalhes=f"Atualização da foto do pet {pet.getNome()}"
            )
            return True
        return False

    @staticmethod
    def remover_pet(id_pet, id_usuario):
        """Remove um pet do sistema"""
        pet = Pet.buscar_por_id(id_pet)
        if not pet:
            QMessageBox.warning(None, "Erro", "Pet não encontrado!")
            return False
            
        if Pet.remover(id_pet):
            LogService.registrar(
                acao="REMOCAO",
                tabela_afetada="PET",
                id_registro=id_pet,
                id_usuario=id_usuario,
                detalhes=f"Remoção do pet {pet.getNome()}"
            )
            return True
        return False

    @staticmethod
    def listar_pets_por_tutor(id_tutor):
        """Lista todos os pets de um tutor"""
        return Pet.listar_por_tutor(id_tutor)