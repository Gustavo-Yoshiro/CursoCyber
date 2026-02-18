from Service import PagamentoService
from Persistencia.Impl import PagamentoPersistenciaImpl
from Validações import validar_cartao_credito, validar_paypal, validar_transferencia_bancaria


class PagamentoPersistencia(PagamentoService):

    def realizarPaypal(Pagamento,Paypal):
        if validar_paypal(Paypal.getEmail()):
            Pagamento.setStatus('Cancelado')
            print('Email invalido!')
        else:
            id = PagamentoPersistenciaImpl.salvarPaypal(Paypal)
            Pagamento.setStatus('Aprovado')
            Pagamento.setMetodoTipo('Paypal')
            Pagamento.setMetodoId(id)
            PagamentoPersistencia.salvarPagamento(Pagamento)
   
    def realizarCredito(Pagamento,CartaoCredito):
        if validar_cartao_credito(CartaoCredito.getCvv(),CartaoCredito.getDataValidade()):
            Pagamento.setStatus('Cancelado')
            print('Cartão invalido!')
        else:
            id = PagamentoPersistenciaImpl.salvarCartao(CartaoCredito)
            Pagamento.setStatus('Aprovado')
            Pagamento.setMetodoTipo('CartaoCredito')
            Pagamento.setMetodoId(id)
            PagamentoPersistencia.salvarPagamento(Pagamento)

    def realizarTransferencia(Pagamento,TransferenciaBancaria):
        if validar_transferencia_bancaria(TransferenciaBancaria.getContaDestino) or validar_transferencia_bancaria(TransferenciaBancaria.getContaOrigem()):
            Pagamento.setStatus('Cancelado')
            print('Conta invalida!')
        else:
            id = PagamentoPersistenciaImpl.salvarTransferencia(TransferenciaBancaria)
            Pagamento.setStatus('Aprovado')
            Pagamento.setMetodoTipo('TransferenciaBancaria')
            Pagamento.setMetodoId(id)
            PagamentoPersistencia.salvarPagamento(Pagamento)
