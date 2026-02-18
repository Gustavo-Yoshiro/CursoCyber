from Persistencia.Entidades.Pessoas import Pessoa
from enum import Enum
from Persistencia.Impl.Banco import BancoDeDados

class Perfil(Enum):
    ATENDENTE = "ATENDENTE"
    VETERINARIO = "VETERINARIO"
    GERENTE = "GERENTE"

class Usuario(Pessoa):
    def __init__(self, id, nome,CPF,idade, telefone, email, username, senha_hash,genero, perfil, data_criacao):
        super().__init__(id, nome, CPF, telefone, email)
        self.__username = username
        self.__senha_hash = senha_hash
        self.__perfil = perfil
        self.__data_criacao = data_criacao
        self.__genero = genero
        self.__idade = idade
    
    # Métodos GET
    def getIdade(self):
        return self.__idade
    
    def getGenero(self):
        return self.__genero
    
    def getUsername(self):
        return self.__username
    
    def getSenhaHash(self):
        return self.__senha_hash
    
    def getPerfil(self):
        return self.__perfil
    
    def getDataCriacao(self):
        return self.__data_criacao
    
    # Métodos SET
    def setIdade(self, idade):
        self.__idade = idade

    def setGenero(self,genero):
        self.__genero = genero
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
            r = resultado[0]
            return Usuario(
                id=r[0],
                nome=r[1],
                CPF=r[3],
                idade=r[5],
                telefone=r[6],
                email=r[7],
                username=r[1],
                senha_hash=r[2],
                genero=r[8],
                perfil=r[9],
                data_criacao=r[10]
            )
        return None
    @staticmethod
    def listar_por_perfil(perfil):
        """Lista todos os usuários com um determinado perfil"""
        banco = BancoDeDados()
        query = "SELECT * FROM usuarios WHERE perfil_id = ?"
        resultados = banco.executar_query(query, (perfil,))
        usuarios = []

        for resultado in resultados:
            usuario = Usuario(
                id=resultado[0],
                nome=resultado[1],
                CPF=resultado[3],
                idade=resultado[5],
                telefone=resultado[6],
                email=resultado[7],
                username=resultado[1],      # Usando o nome como username, como combinado
                senha_hash=resultado[2],
                genero=resultado[8],
                perfil=resultado[9],
                data_criacao=resultado[10]
            )
            usuarios.append(usuario)

        return usuarios

    @staticmethod
    def buscar_por_username(username):
        """Busca um usuário pelo username"""
        banco = BancoDeDados()
        query = "SELECT * FROM usuarios WHERE username = ?"
        resultado = banco.executar_query(query, (username,))
        
        if resultado:
            return Usuario(**dict(resultado[0]))
        return 
    @staticmethod
    def criar(usuario):
        """Persiste um novo usuário no banco de dados"""
        banco = BancoDeDados()
        query = """
        INSERT INTO usuarios 
        (nome, CPF, idade, telefone, email, username, senha_hash, genero, perfil_id, data_criacao)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, datetime('now'))
        """
        
        parametros = (
            usuario.getNome(),
            usuario.getCPF(),
            usuario.getIdade(),
            usuario.getTelefone(),
            usuario.getEmail(),
            usuario.getUsername(),
            usuario.getSenhaHash(),
            usuario.getGenero(),
            usuario.getPerfil()
        )
        
        try:
            # Executa a query e retorna True se foi bem sucedido
            banco.executar(query, parametros)
            return True
        except Exception as e:
            print(f"Erro ao criar usuário: {e}")
            return False    