import hashlib
import secrets
import re

class Criptografia:
    @staticmethod
    def criptografar_senha(senha: str) -> str:
        """
        Criptografa a senha usando PBKDF2-HMAC-SHA256 com salt
        Retorna uma string no formato: salt$hash
        """
        salt = secrets.token_hex(16)
        key = hashlib.pbkdf2_hmac(
            'sha256',
            senha.encode('utf-8'),
            salt.encode('utf-8'),
            100000  # Número de iterações
        )
        return f"{salt}${key.hex()}"

    @staticmethod
    def verificar_senha(senha: str, senha_hash: str) -> bool:
        """
        Verifica se a senha corresponde ao hash armazenado
        """
        try:
            salt, stored_key = senha_hash.split('$')
            new_key = hashlib.pbkdf2_hmac(
                'sha256',
                senha.encode('utf-8'),
                salt.encode('utf-8'),
                100000
            )
            return new_key.hex() == stored_key
        except:
            return False