from Persistencia.Entidades.Usuario import Usuario
from Service.LogService import LogService
from utils.Criptografia import Criptografia
from PyQt6.QtWidgets import QMessageBox
from Persistencia.Impl.Banco import BancoDeDados
class UsuarioService:
    @staticmethod
    def criar_usuario(username, senha, nome,CPF,idade,telefone, email,genero, perfil, id_usuario_criador):
        """Cria um novo usuário no sistema"""
        if Usuario.buscar_por_username(username):
            QMessageBox.warning(None, "Erro", "Username já está em uso!")
            return None
            
        senha_hash = Criptografia.criptografar_senha(senha)
        
        usuario = Usuario(
            id=None,
            nome=nome,
            CPF=CPF,
            idade=idade,
            telefone=telefone,
            email=email,
            username=username,
            senha_hash=senha_hash,
            genero=genero,
            perfil=perfil,
            data_criacao=None  # Será definido no DAO
        )
        
        if Usuario.criar(usuario):
            LogService.registrar(
                acao="CADASTRO",
                tabela_afetada="USUARIO",
                id_registro=usuario.getId(),
                id_usuario=id_usuario_criador,
                detalhes=f"Cadastro do usuário {usuario.getUsername()} como {usuario.getPerfil()}"
            )
            return usuario
        return None

    @staticmethod
    def autenticar_usuario(username, senha):
        """Autentica um usuário"""
        usuario = Usuario.buscar_por_username(username)
        if not usuario:
            return None
            
        if Criptografia.verificar_senha(senha, usuario.getSenhaHash()):
            return usuario
        return None

    @staticmethod
    def buscar_usuario_por_id(id_usuario):
        """Busca um usuário pelo ID"""
        return Usuario.buscar_por_id(id_usuario)

    @staticmethod
    def listar_usuarios_por_perfil(perfil):
        """Lista usuários por perfil"""
        return Usuario.listar_por_perfil(perfil)

    @staticmethod
    def atualizar_senha(id_usuario, nova_senha, id_usuario_alterador):
        """Atualiza a senha de um usuário"""
        usuario = Usuario.buscar_por_id(id_usuario)
        if not usuario:
            QMessageBox.warning(None, "Erro", "Usuário não encontrado!")
            return False
            
        nova_senha_hash = Criptografia.criptografar_senha(nova_senha)
        usuario.setSenhaHash(nova_senha_hash)
        
        if Usuario.atualizar(usuario):
            LogService.registrar(
                acao="ATUALIZACAO",
                tabela_afetada="USUARIO",
                id_registro=usuario.getId(),
                id_usuario=id_usuario_alterador,
                detalhes=f"Atualização da senha do usuário {usuario.getUsername()}"
            )
            return True
        return False

    @staticmethod
    def remover_usuario(id_usuario, id_usuario_removedor):
        """Remove um usuário do sistema"""
        usuario = Usuario.buscar_por_id(id_usuario)
        if not usuario:
            QMessageBox.warning(None, "Erro", "Usuário não encontrado!")
            return False
            
        if Usuario.remover(id_usuario):
            LogService.registrar(
                acao="REMOCAO",
                tabela_afetada="USUARIO",
                id_registro=id_usuario,
                id_usuario=id_usuario_removedor,
                detalhes=f"Remoção do usuário {usuario.getUsername()}"
            )
            return True
        return False
    

    @staticmethod
    def autenticar_por_email(email, senha):
        banco = BancoDeDados()
        query = "SELECT * FROM usuarios WHERE email = ?"
        resultado = banco.executar_query(query, (email,))

        if resultado:
            r = resultado[0]
            usuario = Usuario(
                id=r[0],
                nome=r[1],
                CPF=r[3],
                idade=r[5],
                telefone=r[6],
                email=r[7],       # agora email corretamente na posição
                username=r[1],    # username é o nome (ou ajuste se necessário)
                senha_hash=r[2],
                genero=r[8],
                perfil=r[9],
                data_criacao=r[10]
            )
            if Criptografia.verificar_senha(senha, usuario.getSenhaHash()):
                return usuario
        return None

    @staticmethod
    def autenticar_por_cpf(cpf, senha):
        banco = BancoDeDados()
        querry =  "SELECT * FROM usuarios  WHERE CPF = ?"
        
        
        resul = banco.executar_query(querry,(cpf,))
        resultado = resul[0]
        print(resultado)
        
        if resultado:
            
            usuario = Usuario(
    id=resultado[0],           # 1
    nome=resultado[1],         # 'admin'
    CPF=resultado[3],          # '04521245145'
    idade=resultado[5],        # None
    telefone=resultado[6],     # None
    email=resultado[7],        # '1'  ← agora está onde estava o username
    username=resultado[1],     # 'admin' ← passou a ser o username
    senha_hash=resultado[2],   # hash da senha
    genero=resultado[8],       # None
    perfil=resultado[9],       # 1
    data_criacao=resultado[10] # '2025-06-27 05:33:56'
)
            if Criptografia.verificar_senha(senha, usuario.getSenhaHash()):
                return usuario
        return None