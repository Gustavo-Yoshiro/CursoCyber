from abc import ABC, abstractmethod

class PagamentoPersistencia(ABC):
    @abstractmethod
    def realizarPaypal(Paypal):
        pass
    
    @abstractmethod
    def realizarCredito(CartaoCredito):
        pass

    @abstractmethod
    def realizarTransferencia(TransferenciaBancaria):
        pass
