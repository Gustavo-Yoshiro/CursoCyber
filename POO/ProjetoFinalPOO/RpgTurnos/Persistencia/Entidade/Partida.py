# RpgTurnos/Persistencia/Entidade/Partida.py

class Partida:
    def __init__(self, jogador_id, fase_atual, partida_id=None, data_ultima_salvamento=None):
        """
        Inicializa a entidade Partida.
        :param jogador_id: ID do personagem/jogador associado à partida.
        :param fase_atual: Número da fase atual da partida.
        :param partida_id: ID da partida (opcional, definido pelo banco de dados).
        :param data_ultima_salvamento: Data/hora do último salvamento (pode ser None e definido pelo banco).
        """
        self.__partida_id = partida_id
        self.__jogador_id = jogador_id
        self.__fase_atual = fase_atual
        self.__data_ultima_salvamento = data_ultima_salvamento

    def getId(self):
        return self.__partida_id

    def getJogadorId(self):
        return self.__jogador_id

    def getFaseAtual(self):
        return self.__fase_atual

    def getDataUltimaSalvamento(self):
        return self.__data_ultima_salvamento

    def setId(self, partida_id):
        self.__partida_id = partida_id

    def setJogadorId(self, jogador_id):
        self.__jogador_id = jogador_id

    def setFaseAtual(self, fase_atual):
        self.__fase_atual = fase_atual

    def setDataUltimaSalvamento(self, data_ultima_salvamento):
        self.__data_ultima_salvamento = data_ultima_salvamento