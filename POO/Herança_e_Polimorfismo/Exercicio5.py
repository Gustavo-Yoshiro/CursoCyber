class FormaPagamento:
    def pagar(self, valor):
        raise NotImplementedError("Este método deve ser implementado nas subclasses.")

class Cartao(FormaPagamento):
    def pagar(self, valor):
        print(f"Pagamento de R${valor:.2f} realizado com Cartão.")

class Boleto(FormaPagamento):
    def pagar(self, valor):
        print(f"Pagamento de R${valor:.2f} realizado via Boleto. Gerando código de barras...")

class Pix(FormaPagamento):
    def pagar(self, valor):
        print(f"Pagamento de R${valor:.2f} realizado via Pix. Chave Pix verificada!")

# Testando as implementações
formas = [Cartao(), Boleto(), Pix()]

for forma in formas:
    forma.pagar(100.0)