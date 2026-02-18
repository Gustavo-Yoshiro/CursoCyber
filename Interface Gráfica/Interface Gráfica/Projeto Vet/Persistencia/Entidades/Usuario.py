from Persistencia.Entidades.Pessoas import Pessoa
from enum import Enum
from Persistencia.Impl.Banco import BancoDeDados

class Perfil(Enum):
    ATENDENTE = "ATENDENTE"
    VETERINARIO = "VETERINARIO"
    GERENTE = "GERENTE"

class Usuario(Pessoa):
    def __init__(self, id, nome,CPF, telefone, email, username, senha_hash, perfil, data_criacao):
        super().__init__(id, nome, CPF, telefone, email)
        self.__username = username
        self.__senha_hash = senha_hash
        self.__perfil = perfil
        self.__data_criacao = data_criacao
    
    # Métodos GET
    def getUsername(self):
        return self.__username
    
    def getSenhaHash(self):
        return self.__senha_hash
    
    def getPerfil(self):
        return self.__perfil
    
    def getDataCriacao(self):
        return self.__data_criacao
    
    # Métodos SET
    def setUsername(self, username):
        self.__username = username
    
    def setSenhaHash(self, senha_hash):
        self.__senha_hash = senha_hash
    
    def setPerfil(self, perfil):
        self.__perfil = perfil
    
    def setDataCriacao(self, data_criacao):
        self.__data_criacao = data_criacao
    

    @staticmethod
    def buscar_por_id(id_usuario):
        """Busca um usuário pelo ID no banco de dados"""
        banco = BancoDeDados()
        query = "SELECT * FROM usuarios WHERE id = ?"
        resultado = banco.executar_query(query, (id_usuario,))
        
        if resultado:
            return Usuario(**dict(resultado[0]))  # Assumindo que o resultado é uma lista de tuplas
        return None

    @staticmethod
    def listar_por_perfil(perfil):
        """Lista todos os usuários com um determinado perfil"""
        banco = BancoDeDados()
        query = "SELECT * FROM usuarios WHERE perfil = ?"
        resultados = banco.executar_query(query, (perfil,))
        
        usuarios = []
        for resultado in resultados:
            usuarios.append(Usuario(**dict(resultado)))
        
        return usuarios

    @staticmethod
    def buscar_por_username(username):
        """Busca um usuário pelo username"""
        banco = BancoDeDados()
        query = "SELECT * FROM usuarios WHERE username = ?"
        resultado = banco.executar_query(query, (username,))
        
        if resultado:
            return Usuario(**dict(resultado[0]))
        return None