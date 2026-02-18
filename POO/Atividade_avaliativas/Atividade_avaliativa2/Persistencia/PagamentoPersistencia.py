from abc import ABC, abstractmethod
from Entidades.Pagamentos import Pagamento

class PagamentoPersistencia(ABC):
    @abstractmethod
    def salvarPagamento(Pagamento):
        pass
    
    @abstractmethod
    def salvarPayPal(PayPal):
        pass

    @abstractmethod
    def salvarCartao(Cartao):
        pass

    @abstractmethod
    def salvarTransferencia(Transferencia):
        pass