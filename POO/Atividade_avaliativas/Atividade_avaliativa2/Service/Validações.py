import re
from datetime import datetime

def validar_cartao_credito(cvv, data_validade):
    if not (cvv.isdigit() and len(cvv) == 3):
        return "CVV inválido"
    
    try:
        data_exp = datetime.strptime(data_validade, "%m/%y")
        if data_exp < datetime.now():
            return "Cartão expirado"
    except ValueError:
        return "Formato de data inválido"
    
    return "Cartão válido"

def validar_paypal(email):
    padrao_email = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    if not re.match(padrao_email, email):
        return "E-mail inválido"
    return "E-mail válido"

def validar_transferencia_bancaria(conta):
    if not (conta.isdigit() and len(conta) == 8):
        return "Conta bancária inválida"
    return "Conta bancária válida"

