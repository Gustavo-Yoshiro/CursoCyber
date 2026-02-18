from abc import ABC, abstractmethod

class RpgService(ABC):
    @abstractmethod
    def criar_personagem(self, nome, classe_id):
        """Cria e registra um novo personagem no jogo."""
        pass

    @abstractmethod
    def criar_inimigo(self, nome, tipo, nivel, fase):
        """Cria e registra um novo inimigo no jogo."""
        pass

    @abstractmethod
    def iniciar_partida(self, jogador_id):
        """Inicia uma nova partida no jogo."""
        pass

    @abstractmethod
    def carregar_partida(self):
        """Carrega a última partida salva."""
        pass
