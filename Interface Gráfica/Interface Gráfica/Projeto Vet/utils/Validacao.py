import re
from datetime import datetime
from PyQt6.QtWidgets import QMessageBox

class Validadores:
    @staticmethod
    def validar_cpf(cpf: str) -> bool:
        """
        Valida um CPF brasileiro (apenas dígitos, com ou sem formatação)
        Retorna True se for válido
        """
        # Remove caracteres não numéricos
        cpf = re.sub(r'[^0-9]', '', cpf)
        
        # Verifica se tem 11 dígitos ou se todos são iguais
        if len(cpf) != 11 or cpf == cpf[0] * 11:
            return False
        
        # Calcula o primeiro dígito verificador
        soma = 0
        for i in range(9):
            soma += int(cpf[i]) * (10 - i)
        resto = soma % 11
        digito1 = 0 if resto < 2 else 11 - resto
        
        # Calcula o segundo dígito verificador
        soma = 0
        for i in range(10):
            soma += int(cpf[i]) * (11 - i)
        resto = soma % 11
        digito2 = 0 if resto < 2 else 11 - resto
        
        # Verifica se os dígitos calculados conferem
        return cpf[-2:] == f"{digito1}{digito2}"

    @staticmethod
    def validar_email(email: str) -> bool:
        """
        Valida um endereço de email
        Retorna True se for válido
        """
        regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(regex, email) is not None

    @staticmethod
    def validar_telefone(telefone: str) -> bool:
        """
        Valida um número de telefone brasileiro
        Aceita formatos com ou sem máscara
        """
        telefone = re.sub(r'[^0-9]', '', telefone)
        # Verifica se tem 10 ou 11 dígitos (fixo ou celular)
        return len(telefone) in (10, 11)

    @staticmethod
    def validar_data(data_str: str, formato='%d/%m/%Y') -> bool:
        """
        Valida uma data no formato especificado
        Retorna True se for válida
        """
        try:
            datetime.strptime(data_str, formato)
            return True
        except ValueError:
            return False

    @staticmethod
    def validar_hora(hora_str: str) -> bool:
        """
        Valida um horário no formato HH:MM
        Retorna True se for válido
        """
        try:
            horas, minutos = map(int, hora_str.split(':'))
            return 0 <= horas < 24 and 0 <= minutos < 60
        except:
            return False

    @staticmethod
    def formatar_cpf(cpf: str) -> str:
        """
        Formata um CPF no padrão 000.000.000-00
        """
        cpf = re.sub(r'[^0-9]', '', cpf)
        if len(cpf) != 11:
            return cpf
        return f"{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:]}"

    @staticmethod
    def formatar_telefone(telefone: str) -> str:
        """
        Formata um telefone no padrão (00) 0000-0000 ou (00) 00000-0000
        """
        telefone = re.sub(r'[^0-9]', '', telefone)
        if len(telefone) == 10:
            return f"({telefone[:2]}) {telefone[2:6]}-{telefone[6:]}"
        elif len(telefone) == 11:
            return f"({telefone[:2]}) {telefone[2:7]}-{telefone[7:]}"
        return telefone