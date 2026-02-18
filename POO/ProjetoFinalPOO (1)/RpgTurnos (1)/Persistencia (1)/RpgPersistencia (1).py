from abc import ABC, abstractmethod

class RpgPersistencia(ABC):
    @abstractmethod
    def salvar_classe(self, nome, habilidade_especial, ataque_bonus, vida_bonus, defesa_bonus):
        """Insere uma nova classe de personagem no sistema de persistência."""
        pass

    @abstractmethod
    def salvar_personagem(self, nome, classe_id, nivel, vida, ataque, defesa, pontos_atributo, forca, inteligencia, agilidade):
        """Insere um personagem vinculado a uma classe no sistema de persistência."""
        pass

    @abstractmethod
    def salvar_inimigo(self, nome, tipo, nivel, vida, ataque, defesa, fase):
        """Insere um inimigo no sistema de persistência."""
        pass

    @abstractmethod
    def salvar_partida(self, jogador_id, fase_atual):
        """Salva uma partida no sistema de persistência."""
        pass

    @abstractmethod
    def atualizar_atributo_personagem(self, personagem_id, atributo, quantidade):
        """Atualiza um atributo específico do personagem no sistema de persistência."""
        pass

    @abstractmethod
    def carregar_ultima_partida(self):
        """Retorna a última partida salva no sistema de persistência."""
        pass