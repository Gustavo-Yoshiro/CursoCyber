from Persistencia.PagamentoPersistencia import PagamentoPersistencia
from Impl.BancoDeDados import BancoDeDados

class PagamentoPersistenciaImpl(PagamentoPersistencia):
    def __init__(self, banco_de_dados : BancoDeDados):
        self.banco = banco_de_dados

    def salvarPagamento(self,Pagamento):
        sql = 'INSERT INTO Pagamento (data_hora, valor, status, metodo_tipo, metodo_id, usuario_id) VALUES (?, ?, ?, ?, ?, ?)'
        parametros = []
        parametros.append(Pagamento.getDataHora())
        parametros.append(Pagamento.getValor())
        parametros.append(Pagamento.getStatus())
        parametros.append(Pagamento.getMetodoTipo())
        parametros.append(Pagamento.getMetodoId())
        parametros.append(Pagamento.getUsuarioId())

        self.banco.executar(sql,parametros)


    def salvarPayPal(self,PayPal):
        sql = 'INSERT INTO PayPal (email, senha) VALUES (?, ?)'
        parametros = []
        parametros.append(PayPal.getEmail())
        parametros.append(PayPal.getSenha())

        cursor = self.banco.executar(sql,parametros)
        id_gerado = cursor.lastrowid  
        return id_gerado

        

    def salvarCartao(self,Cartao):
        sql = 'INSERT INTO CartaoCredito (numero, nome, data_validade, cvv) VALUES (?, ?, ?, ?)'
        parametros = []
        parametros.append(Cartao.getNumero())
        parametros.append(Cartao.getNome())
        parametros.append(Cartao.getDataValidade())
        parametros.append(Cartao.getCvv())

        cursor = self.banco.executar(sql,parametros)
        id_gerado = cursor.lastrowid  
        return id_gerado

    def salvarTransferencia(self,Transferencia):
        sql = 'INSERT INTO TransferenciaBancaria (codigo_banco, conta_origem, conta_destino) VALUES (?, ?, ?)'
        parametros = []
        parametros.append(Transferencia.getCodigoBanco())
        parametros.append(Transferencia.getContaOrigem())
        parametros.append(Transferencia.getContaDestino())

        cursor = self.banco.executar(sql,parametros)
        id_gerado = cursor.lastrowid  
        return id_gerado