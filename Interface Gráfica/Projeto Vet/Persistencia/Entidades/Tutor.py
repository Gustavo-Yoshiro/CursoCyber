from Persistencia.Entidades.Pessoas import Pessoa
from Persistencia.Impl.Banco import BancoDeDados

class Tutor(Pessoa):
    def __init__(self, id, nome, CPF, telefone, email, genero, data_cadastro, endereco=None):
        super().__init__(id, nome, CPF, telefone, email)
        self.__genero = genero
        self.__data_cadastro = data_cadastro
        self.__endereco = endereco
    @property
    def id(self):
        return self.getId()
    @property
    def nome(self):
        return self.getNome()
    
    @property
    def telefone(self):
        return self.getTelefone()
    
    @property
    def email(self):
        return self.getEmail()
    
    @property
    def cpf(self):
        return self.getCPF()
    
    @property
    def genero(self):
        return self.__genero
    
    @property
    def data_cadastro(self):
        return self.__data_cadastro
    
    @property
    def endereco(self):
        return self.__endereco
    
    @nome.setter
    def nome(self, nome):
        self.setNome(nome)
    
    @telefone.setter
    def telefone(self, telefone):
        self.setTelefone(telefone)
    
    @email.setter
    def email(self, email):
        self.setEmail(email)
    
    @cpf.setter
    def cpf(self, cpf):
        self.setCPF(cpf)
    
    @genero.setter
    def genero(self, genero):
        self.__genero = genero
    
    @data_cadastro.setter
    def data_cadastro(self, data_cadastro):
        self.__data_cadastro = data_cadastro
        
    @endereco.setter
    def endereco(self, endereco):
        self.__endereco = endereco

    @staticmethod
    def cadastrar(tutor):
        banco = BancoDeDados()
        query = """
        INSERT INTO tutores 
        (nome, cpf, telefone, email, genero, data_cadastro, endereco) 
        VALUES (?, ?, ?, ?, ?, datetime('now'), ?)
        """
        parametros = (
            tutor.nome,
            tutor.cpf,
            tutor.telefone,
            tutor.email,
            tutor.genero,
            tutor.endereco
        )
        
        try:
            tutor.id = banco.executar(query, parametros)
            return tutor.id is not None
        except Exception as e:
            print(f"Erro ao cadastrar tutor: {e}")
            return False

    @staticmethod
    def buscar_por_id(id_tutor):
        banco = BancoDeDados()
        query = """
        SELECT id, nome, cpf, telefone, email, genero, data_cadastro, endereco 
        FROM tutores WHERE id = ?
        """
        resultado = banco.executar_query(query, (id_tutor,), fetchone=True)
        
        if resultado:
            return Tutor(
                id=resultado[0],
                nome=resultado[1],
                CPF=resultado[2],
                telefone=resultado[3],
                email=resultado[4],
                genero=resultado[5],
                data_cadastro=resultado[6],
                endereco=resultado[7]
            )
        return None

    @staticmethod
    def buscar_por_cpf(cpf):
        banco = BancoDeDados()
        query = """
        SELECT id, nome, cpf, telefone, email, genero, data_cadastro, endereco 
        FROM tutores WHERE cpf = ?
        """
        resultado = banco.executar_query(query, (cpf,), fetchone=True)
        
        if resultado:
            return Tutor(
                id=resultado[0],
                nome=resultado[1],
                CPF=resultado[2],
                telefone=resultado[3],
                email=resultado[4],
                genero=resultado[5],
                data_cadastro=resultado[6],
                endereco=resultado[7]
            )
        return None

    @staticmethod
    def buscar_por_nome(nome):
        banco = BancoDeDados()
        query = """
        SELECT id, nome, cpf, telefone, email, genero, data_cadastro, endereco 
        FROM tutores WHERE nome LIKE ?
        """
        resultados = banco.executar_query(query, (f"%{nome}%",))
        
        tutores = []
        for resultado in resultados:
            tutores.append(Tutor(
                id=resultado[0],
                nome=resultado[1],
                CPF=resultado[2],
                telefone=resultado[3],
                email=resultado[4],
                genero=resultado[5],
                data_cadastro=resultado[6],
                endereco=resultado[7]
            ))
        return tutores

    @staticmethod
    def atualizar(id_tutor, **kwargs):
        campos_permitidos = {'nome', 'cpf', 'telefone', 'email', 'genero', 'endereco'}
        campos_atualizar = {k: v for k, v in kwargs.items() if k in campos_permitidos}
        
        if not campos_atualizar:
            return False
            
        banco = BancoDeDados()
        sets = ", ".join([f"{k} = ?" for k in campos_atualizar.keys()])
        valores = list(campos_atualizar.values())
        valores.append(id_tutor)
        
        query = f"UPDATE tutores SET {sets} WHERE id = ?"
        
        try:
            banco.executar(query, valores)
            return True
        except Exception as e:
            print(f"Erro ao atualizar tutor: {e}")
            return False

    @staticmethod
    def remover(id_tutor):
        banco = BancoDeDados()
        query = "DELETE FROM tutores WHERE id = ?"
        
        try:
            banco.executar(query, (id_tutor,))
            return True
        except Exception as e:
            print(f"Erro ao remover tutor: {e}")
            return False

    @staticmethod
    def listar_todos():
        banco = BancoDeDados()
        query = """
        SELECT id, nome, cpf, telefone, email, genero, data_cadastro, endereco 
        FROM tutores ORDER BY nome
        """
        resultados = banco.executar_query(query)
        
        tutores = []
        for resultado in resultados:
            tutores.append(Tutor(
                id=resultado[0],
                nome=resultado[1],
                CPF=resultado[2],
                telefone=resultado[3],
                email=resultado[4],
                genero=resultado[5],
                data_cadastro=resultado[6],
                endereco=resultado[7]
            ))
        return tutores