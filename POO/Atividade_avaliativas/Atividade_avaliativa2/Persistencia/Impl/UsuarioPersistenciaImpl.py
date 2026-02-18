from Persistencia.UsuarioPersistencia import UsuarioPersistencia
from BancoDeDados import BancoDeDados 

class UsuarioPersistenciaImpl(UsuarioPersistencia):
    def __init__(self, banco_de_dados: BancoDeDados):
        self.banco = banco_de_dados  

    def obterMetodosUsuario(self, usuario_id):
        consulta = """
            SELECT p.data_hora, p.valor, p.status, p.metodo_tipo, 
            c.numero AS cartao_credito, pp.email AS paypal, tb.codigo_banco AS transferencia_bancaria
            FROM Pagamento p
            LEFT JOIN CartaoCredito c ON p.metodo_id = c.id AND p.metodo_tipo = 'CartaoCredito'
            LEFT JOIN PayPal pp ON p.metodo_id = pp.id AND p.metodo_tipo = 'PayPal'
            LEFT JOIN TransferenciaBancaria tb ON p.metodo_id = tb.id AND p.metodo_tipo = 'TransferenciaBancaria'
            WHERE p.usuario_id = ?;
        """
        return self.banco.executarQuery(consulta, [usuario_id])  
    
       
    def cadastrarUsuario(self,usuario):
        sql = 'INSERT INTO Usuario (nome,cpf) VALUES (?,?)'
        parametros = []
        parametros.append(usuario.getNome())
        parametros.append(usuario.gefCpf())
        self.banco.executar(sql,parametros)
        
    
    def buscarUsuario(self,cpf):
        sql = 'SELECT FROM Usuario WHERE usuario_id = ?'
        parametros = []
        parametros.append(cpf)
        self.banco.executar(sql,parametros)
