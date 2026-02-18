from Persistencia.Impl.Banco import BancoDeDados
from Persistencia.Entidades.Atendimento import Atendimento
from Service.LogService import LogService
from datetime import datetime
from typing import List
import sqlite3

class AtendimentoService:
    @staticmethod
    def registrar_atendimento(data, hora, pet_id, tipo_atendimento_id, 
                            veterinario_id, atendente_id, descricao=None, diagnostico=None):
        """Registra um novo atendimento veterinário"""
        banco = BancoDeDados()
        query = """
        INSERT INTO atendimentos 
        (data, hora, pet_id, tipo_atendimento_id, veterinario_id, 
         atendente_id, descricao, diagnostico, data_registro) 
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, datetime('now'))
        """
        parametros = (data, hora, pet_id, tipo_atendimento_id, veterinario_id, 
                     atendente_id, descricao, diagnostico)
        
        try:
            atendimento_id = banco.executar_query(query, parametros, retornar_id=True)
            
            if atendimento_id:
                LogService.registrar(
                    acao="REGISTRO_ATENDIMENTO",
                    tabela_afetada="ATENDIMENTOS",
                    id_registro=atendimento_id,
                    id_usuario=atendente_id,
                    detalhes=f"Atendimento {tipo_atendimento_id} registrado para pet {pet_id}"
                )
                return AtendimentoService.buscar_por_id(atendimento_id)
        except Exception as e:
            print(f"Erro ao registrar atendimento: {e}")
            return None

    # No AtendimentoService.py
    @staticmethod
    def buscar_por_id(atendimento_id):
        try:
            conn = sqlite3.connect('clinica_veterinaria.db')
            cursor = conn.cursor()
            
            cursor.execute("""
                SELECT a.*, p.nome AS pet_nome, t.nome AS tutor_name,
                    v.nome AS veterinario_nome, ta.nome AS tipo_atendimento_nome
                FROM atendimentos a
                LEFT JOIN pets p ON a.pet_id = p.id
                LEFT JOIN tutores t ON p.tutor_id = t.id
                LEFT JOIN usuarios v ON a.veterinario_id = v.id
                LEFT JOIN tipos_atendimento ta ON a.tipo_atendimento_id = ta.id
                WHERE a.id = ?
            """, (atendimento_id,))
            
            columns = [column[0] for column in cursor.description]
            dados = dict(zip(columns, cursor.fetchone()))
            
            return dados
            
        except Exception as e:
            print(f"Erro ao buscar atendimento: {e}")
            return None
        finally:
            conn.close()
    @staticmethod
    def atualizar_atendimento(atendimento_id, **dados):
        """Atualiza um atendimento existente"""
        banco = BancoDeDados()
        campos = []
        parametros = []
        
        for campo, valor in dados.items():
            campos.append(f"{campo} = ?")
            parametros.append(valor)
        
        parametros.append(atendimento_id)
        query = f"UPDATE atendimentos SET {', '.join(campos)} WHERE id = ?"
        
        try:
            if banco.executar_query(query, parametros):
                return AtendimentoService.buscar_por_id(atendimento_id)
        except Exception as e:
            print(f"Erro ao atualizar atendimento: {e}")
            return None

    @staticmethod
    def listar_por_pet(pet_id):
        """Lista atendimentos de um pet específico"""
        banco = BancoDeDados()
        query = """
        SELECT a.*, ta.nome as tipo_atendimento, v.nome as veterinario_nome
        FROM atendimentos a
        LEFT JOIN tipos_atendimento ta ON a.tipo_atendimento_id = ta.id
        LEFT JOIN usuarios v ON a.veterinario_id = v.id
        WHERE a.pet_id = ?
        ORDER BY a.data DESC, a.hora DESC
        """
        resultados = banco.executar_query(query, (pet_id,))
        
        return [Atendimento(**dict(r)) for r in resultados]

    @staticmethod
    def listar_por_periodo(data_inicio, data_fim):
        """Lista atendimentos por período"""
        banco = BancoDeDados()
        query = """
        SELECT a.*, p.nome as pet_nome, ta.nome as tipo_atendimento
        FROM atendimentos a
        LEFT JOIN pets p ON a.pet_id = p.id
        LEFT JOIN tipos_atendimento ta ON a.tipo_atendimento_id = ta.id
        WHERE a.data BETWEEN ? AND ?
        ORDER BY a.data, a.hora
        """
        resultados = banco.executar_query(query, (data_inicio, data_fim))
        
        return [Atendimento(**dict(r)) for r in resultados]

    @staticmethod
    def listar_tipos_atendimento():
        """Lista todos os tipos de atendimento cadastrados"""
        banco = BancoDeDados()
        query = "SELECT * FROM tipos_atendimento ORDER BY nome"
        resultados = banco.executar_query(query)
        
        return [{"id": r[0], "nome": r[1], "descricao": r[2]} for r in resultados]
    @staticmethod
    def listar_todos() -> List[Atendimento]:
        """Lista todos os atendimentos com informações completas"""
        try:
            banco = BancoDeDados()
            
            # Query que busca todos os atendimentos com informações relacionadas
            sql = """
                SELECT 
                    a.id,
                    a.data,
                    a.hora,
                    a.descricao,
                    a.diagnostico,
                    a.data_registro,
                    p.id as pet_id,
                    p.nome as pet_nome,
                    t.id as tutor_id,
                    t.nome as tutor_nome,
                    vet.id as vet_id,
                    vet.nome as vet_nome,
                    ate.id as ate_id,
                    ate.nome as ate_nome,
                    ta.id as tipo_id,
                    ta.nome as tipo_nome
                FROM 
                    atendimentos a
                LEFT JOIN pets p ON a.pet_id = p.id
                LEFT JOIN tutores t ON p.tutor_id = t.id
                LEFT JOIN usuarios vet ON a.veterinario_id = vet.id
                LEFT JOIN usuarios ate ON a.atendente_id = ate.id
                LEFT JOIN tipos_atendimento ta ON a.tipo_atendimento_id = ta.id
                ORDER BY a.data DESC, a.hora DESC
            """
            
            resultados = banco.executar_query(sql)
            
            atendimentos = []
            for row in resultados:
                atendimento = Atendimento(
                    id=row[0],
                    data=row[1],
                    hora=row[2],
                    descricao=row[3],
                    diagnostico=row[4],
                    data_registro=row[5],
                    pet_id=row[6],
                    pet_nome=row[7],
                    tutor_id=row[8],
                    tutor_nome=row[9],
                    veterinario_id=row[10],
                    veterinario_nome=row[11],
                    atendente_id=row[12],
                    atendente_nome=row[13],
                    tipo_atendimento_id=row[14],
                    tipo_atendimento_nome=row[15]
                )
                atendimentos.append(atendimento)
                
            return atendimentos
            
        except Exception as e:
            print(f"Erro ao listar atendimentos: {e}")
            raise
    @staticmethod
    def registrar_diagnostico(atendimento_id, veterinario_id, diagnostico, tratamento=None):
        """
        Registra ou atualiza o diagnóstico de um atendimento
        
        Args:
            atendimento_id: ID do atendimento
            veterinario_id: ID do veterinário responsável
            diagnostico: Texto do diagnóstico
            tratamento: Texto do tratamento recomendado (opcional)
            
        Returns:
            bool: True se bem-sucedido, False caso contrário
        """
        try:
            conn = sqlite3.connect('clinica_veterinaria.db')
            cursor = conn.cursor()
            
            # Verifica se o atendimento existe
            cursor.execute("SELECT id FROM atendimentos WHERE id = ?", (atendimento_id,))
            if not cursor.fetchone():
                raise ValueError("Atendimento não encontrado")
            
            # Atualiza o atendimento com diagnóstico e veterinário
            cursor.execute("""
                UPDATE atendimentos SET
                    diagnostico = ?,
                    veterinario_id = ?,
                    data_registro = ?
                WHERE id = ?
            """, (
                diagnostico,
                veterinario_id,
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                atendimento_id
            ))
            
            conn.commit()
            return True
            
        except sqlite3.Error as e:
            print(f"Erro ao registrar diagnóstico: {e}")
            conn.rollback()
            return False
            
        except Exception as e:
            print(f"Erro inesperado: {e}")
            return False
            
        finally:
            if conn:
                conn.close()

    @staticmethod
    def buscar_diagnostico(atendimento_id):
        """
        Busca os dados de diagnóstico de um atendimento
        
        Args:
            atendimento_id: ID do atendimento
            
        Returns:
            dict: {'diagnostico': texto, 'veterinario_id': id, 'data_registro': data} ou None
        """
        try:
            conn = sqlite3.connect('clinica_veterinaria.db')
            cursor = conn.cursor()
            
            cursor.execute("""
                SELECT diagnostico, veterinario_id, data_registro
                FROM atendimentos
                WHERE id = ?
            """, (atendimento_id,))
            
            resultado = cursor.fetchone()
            if resultado:
                return {
                    'diagnostico': resultado[0],
                    'veterinario_id': resultado[1],
                    'data_registro': resultado[2]
                }
            return None
            
        except sqlite3.Error as e:
            print(f"Erro ao buscar diagnóstico: {e}")
            return None
            
        finally:
            if conn:
                conn.close()