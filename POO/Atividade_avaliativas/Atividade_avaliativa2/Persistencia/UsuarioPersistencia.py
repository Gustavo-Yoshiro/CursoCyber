from abc import ABC, abstractmethod

class UsuarioPersistencia(ABC):
    @abstractmethod
    def obterMetodosUsuario(usuario_id):
        pass

    @abstractmethod
    def cadastrarUsuario():
        pass
    
    @abstractmethod
    def buscarUsuario(cpf):
        pass
