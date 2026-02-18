from PyQt6.QtWidgets import QMessageBox
from Persistencia.Impl.Banco import BancoDeDados
from Service.LogService import LogService

class PetService:
    
    @staticmethod
    def criar_pet(nome, especie, raca, tutor_id, id_usuario_logado, **kwargs):
        """Cadastra novo pet usando executar()"""
        banco = BancoDeDados()
        query = """
        INSERT INTO pets 
        (nome, especie, raca, tutor_id, sexo, idade, cor, data_nascimento, peso, castrado) 
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        parametros = (
            nome, especie, raca, tutor_id,
            kwargs.get('sexo'),
            kwargs.get('idade'),
            kwargs.get('cor'),
            kwargs.get('data_nascimento'),
            kwargs.get('peso'),
            kwargs.get('castrado', False)
        )
        
        try:
            pet_id = banco.executar(query, parametros)
            
            if pet_id:
                LogService.registrar(
                    acao="CADASTRO",
                    tabela_afetada="pets",
                    id_registro=pet_id,
                    usuario_id=id_usuario_logado,
                    detalhes=f"Cadastro do pet {nome}"
                )
                return pet_id
        except Exception as e:
            QMessageBox.critical(None, "Erro", f"Falha ao cadastrar pet: {str(e)}")
            return None

    @staticmethod
    def buscar_por_id(pet_id):
        """Busca pet por ID usando executar_query()"""
        banco = BancoDeDados()
        query = """
        SELECT p.*, t.nome as tutor_nome 
        FROM pets p
        LEFT JOIN tutores t ON p.tutor_id = t.id
        WHERE p.id = ?
        """
        try:
            resultado = banco.executar_query(query, (pet_id,), fetchone=True)
            if resultado:
                return {
                    'id': resultado[0],
                    'nome': resultado[1],
                    'especie': resultado[2],
                    'raca': resultado[3],
                    'tutor_nome': resultado[12]  # Ajuste o índice conforme seu SELECT
                }
            return None
        except Exception as e:
            print(f"Erro ao buscar pet: {e}")
            return None

    @staticmethod
    def listar_todos():
        """Lista todos os pets usando executar_query()"""
        banco = BancoDeDados()
        query = """
        SELECT p.id, p.nome, p.especie, p.raca, t.nome as tutor_nome 
        FROM pets p
        LEFT JOIN tutores t ON p.tutor_id = t.id
        ORDER BY p.nome
        """
        try:
            resultados = banco.executar_query(query)
            pets = []
            for r in resultados:
                pets.append({
                    'id': r[0],
                    'nome': r[1],
                    'especie': r[2],
                    'raca': r[3],
                    'tutor_nome': r[4]
                })
            return pets
        except Exception as e:
            print(f"Erro ao listar pets: {e}")
            return []

    @staticmethod
    def atualizar_pet(pet_id, id_usuario_logado, **dados):
        """Atualiza pet usando executar()"""
        campos_validos = ['nome', 'especie', 'raca', 'sexo', 'idade', 
                         'cor', 'data_nascimento', 'peso', 'castrado', 'tutor_id']
        
        dados = {k: v for k, v in dados.items() if k in campos_validos}
        
        if not dados:
            return False
            
        banco = BancoDeDados()
        sets = ", ".join([f"{k} = ?" for k in dados.keys()])
        valores = list(dados.values()) + [pet_id]
        
        query = f"UPDATE pets SET {sets} WHERE id = ?"
        
        try:
            banco.executar(query, valores)
            LogService.registrar(
                acao="ATUALIZACAO",
                tabela_afetada="pets",
                id_registro=pet_id,
                usuario_id=id_usuario_logado,
                detalhes=f"Atualização do pet ID {pet_id}"
            )
            return True
        except Exception as e:
            QMessageBox.critical(None, "Erro", f"Falha ao atualizar pet: {str(e)}")
            return False

    @staticmethod
    def remover_pet(pet_id, id_usuario_logado):
        """Remove pet usando executar()"""
        banco = BancoDeDados()
        query = "DELETE FROM pets WHERE id = ?"
        
        try:
            pet = PetService.buscar_por_id(pet_id)
            if not pet:
                return False
                
            banco.executar(query, (pet_id,))
            LogService.registrar(
                acao="REMOCAO",
                tabela_afetada="pets",
                id_registro=pet_id,
                usuario_id=id_usuario_logado,
                detalhes=f"Remoção do pet {pet['nome']}"
            )
            return True
        except Exception as e:
            QMessageBox.critical(None, "Erro", f"Falha ao remover pet: {str(e)}")
            return False