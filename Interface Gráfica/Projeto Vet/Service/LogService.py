from Persistencia.Impl.Banco import BancoDeDados
from Persistencia.Entidades.Log import Log
from datetime import datetime

class LogService:
    
    @staticmethod
    def registrar(acao, tabela_afetada, id_registro, usuario_id, detalhes=None):
        """
        Registra uma nova entrada de log no sistema
        
        Args:
            acao (str): Ação realizada (ex: 'INSERT', 'UPDATE', 'DELETE')
            tabela_afetada (str): Nome da tabela afetada
            id_registro (int): ID do registro afetado
            usuario_id (int): ID do usuário que realizou a ação
            detalhes (str, optional): Detalhes adicionais
            
        Returns:
            bool: True se bem-sucedido, False caso contrário
        """
        banco = BancoDeDados()
        query = """
        INSERT INTO logs 
        (acao, tabela_afetada, id_registro, usuario_id, detalhes, data_hora) 
        VALUES (?, ?, ?, ?, ?, ?)
        """
        data_atual = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        parametros = (acao, tabela_afetada, id_registro, usuario_id, detalhes, data_atual)
        
        try:
            banco.executar(query, parametros)
            return True
        except Exception as e:
            print(f"Erro ao registrar log: {e}")
            return False
    
    @staticmethod
    def obter_logs(tabela=None, usuario_id=None, data_inicio=None, data_fim=None, limite=None):
        """
        Obtém logs com filtros opcionais
        
        Args:
            tabela (str, optional): Filtra por tabela afetada
            usuario_id (int, optional): Filtra por ID do usuário
            data_inicio (str, optional): Data no formato 'YYYY-MM-DD'
            data_fim (str, optional): Data no formato 'YYYY-MM-DD'
            limite (int, optional): Limite de registros retornados
            
        Returns:
            list[Log]: Lista de objetos Log ordenados por data decrescente
        """
        banco = BancoDeDados()
        query = """
        SELECT id, acao, tabela_afetada, id_registro, usuario_id, 
               data_hora, detalhes 
        FROM logs 
        WHERE 1=1
        """
        parametros = []
        
        # Aplica filtros
        if tabela:
            query += " AND tabela_afetada = ?"
            parametros.append(tabela)
            
        if usuario_id:
            query += " AND usuario_id = ?"
            parametros.append(usuario_id)
            
        if data_inicio:
            query += " AND DATE(data_hora) >= ?"
            parametros.append(data_inicio)
            
        if data_fim:
            query += " AND DATE(data_hora) <= ?"
            parametros.append(data_fim)
            
        query += " ORDER BY data_hora DESC"
        
        if limite:
            query += " LIMIT ?"
            parametros.append(limite)
        
        try:
            resultados = banco.executar_query(query, tuple(parametros)) if parametros else banco.executar_query(query)
            logs = []
            for r in resultados:
                logs.append(Log(
                    id=r[0],
                    acao=r[1],
                    tabela_afetada=r[2],
                    id_registro=r[3],
                    usuario_id=r[4],
                    data_hora=datetime.strptime(r[5], '%Y-%m-%d %H:%M:%S'),
                    detalhes=r[6]
                ))
            return logs
        except Exception as e:
            print(f"Erro ao obter logs: {e}")
            return []
    
    @staticmethod
    def listar_logs():
        """
        Lista todos os logs do sistema (método compatível com a chamada original)
        
        Returns:
            list[Log]: Lista de todos os logs ordenados por data decrescente
        """
        return LogService.obter_logs()