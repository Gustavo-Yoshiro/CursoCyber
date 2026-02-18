from Persistencia.Entidades.Log import Log

class LogService:
    @staticmethod
    def registrar(acao, tabela_afetada, id_registro, id_usuario, detalhes=None):
        Log.registrar(acao, tabela_afetada, id_registro, id_usuario, detalhes)

    @staticmethod
    def obter_logs(tabela=None, id_usuario=None, data_inicio=None, data_fim=None):
        return Log.obter_logs(tabela, id_usuario, data_inicio, data_fim)

    @staticmethod
    def obter_logs_usuarios(id_usuario=None):
        return LogService.obter_logs(tabela="USUARIO", id_usuario=id_usuario)

    @staticmethod
    def obter_logs_atendimentos(id_usuario=None):
        return LogService.obter_logs(tabela="ATENDIMENTO", id_usuario=id_usuario)