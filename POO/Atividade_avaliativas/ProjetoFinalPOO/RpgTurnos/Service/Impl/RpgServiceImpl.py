# RpgTurnos/Service/Impl/RpgServiceImpl.py
from RpgTurnos.Service.RpgService import RpgService
from RpgTurnos.Persistencia.Impl.RpgPersistenciaImpl import RpgPersistenciaImpl
from RpgTurnos.Persistencia.Entidade.Jogador import Jogador
from RpgTurnos.Persistencia.Entidade.Inimigo import Inimigo
from RpgTurnos.Persistencia.Entidade.Partida import Partida  
from RpgTurnos.Service.Impl.InimigoServiceImpl import InimigoServiceImpl

class RpgServiceImpl(RpgService):
    def __init__(self, persistencia: RpgPersistenciaImpl):
        self.persistencia = persistencia

    def criar_personagem(self, nome, classe_id):
        jogador = Jogador(0, 0, nome, int(classe_id), 1, 100, 15, 5, 0, 0, 10, 10, 10, 20)
        self.persistencia.salvar_personagem(jogador)
        print(f"Personagem {nome} criado com sucesso!")

    def criar_inimigo(self, nome, tipo, nivel, fase):
        inimigo = Inimigo(nome, tipo, nivel, 50, 10, 2, 10, 10, 10, fase)
        self.persistencia.salvar_inimigo(inimigo)
        print(f"Inimigo {nome} criado na fase {fase}!")

    def iniciar_partida(self, jogador_id):
        partida = Partida(jogador_id, 1)
        self.persistencia.salvar_partida(partida)
        print(f"Partida iniciada para o jogador {jogador_id} na fase 1!")

    def carregar_partida(self):
        return self.persistencia.carregar_ultima_partida()

    def avancar_fase(self, jogador_id):
        partida = self.persistencia.carregar_ultima_partida()
        if partida:
            nova_fase = partida["fase_atual"] + 1
            self.persistencia.atualizar_fase(jogador_id, nova_fase)
            print(f"Jogador {jogador_id} avançou para a fase {nova_fase}!")
            
        else:
            print("Não foi possível avançar de fase. Partida não encontrada.")

    def derrotar_inimigo(self, jogador_id, inimigo_id):
        inimigo = self.persistencia.carregar_inimigo(inimigo_id)
        jogador = self.persistencia.carregar_personagem(jogador_id)
        if inimigo and jogador:
            
            inimigo_service = InimigoServiceImpl()
            xp_ganho = inimigo_service.calcular_xp_ganho(inimigo, jogador)
            self.aplicar_xp(jogador_id, xp_ganho)
            print(f"{jogador['nome']} derrotou {inimigo['nome']} e ganhou {xp_ganho} XP!")
        else:
            print("Dados inconsistentes ao processar a derrota do inimigo.")



    def aplicar_xp(self, jogador_id, xp):
        
        jogador = self.persistencia.carregar_personagem(jogador_id)
        if jogador:
            nova_experiencia = jogador["experiencia"] + xp
            if nova_experiencia >= jogador["nivel"] * 10:
                novo_nivel = jogador["nivel"] + 1
                nova_experiencia = 0
                novo_pontos_atributo = jogador["pontos_atributo"] + 5
                print(f"{jogador['nome']} subiu para o nível {novo_nivel} e agora possui {novo_pontos_atributo} pontos de atributo!")
            else:
                print(f"{jogador['nome']} ganhou {xp} XP, totalizando {nova_experiencia} XP.")
        else:
            print("Jogador não encontrado para atualizar o XP.")

    def verificar_derrota(self, jogador_id):
        personagem = self.persistencia.carregar_personagem(jogador_id)
        partida = self.persistencia.carregar_ultima_partida()

        print(partida)
        if personagem and personagem["vida"] <= 0 and partida:
            nova_fase = max(1, partida["fase_atual"] - 1)
            self.persistencia.atualizar_fase(jogador_id, nova_fase)
            print(f"{personagem['nome']} foi derrotado! Voltando para a fase {nova_fase}.")
        else:
            print("Verificação de derrota não aplicável.")

    '''def entrar_loja(self, jogador_id):
        print("\n=== LOJA ===")
        loja_itens = self.persistencia.carregar_loja()
        for item in loja_itens:
            print(f"{item[0]} disponível por {item[1]} ouro.")
        print("1 - Comprar Poção (10 ouro)")
        print("2 - Voltar")
        
        escolha = input("Escolha sua ação: ")
        if escolha == "1":
            self.comprar_item(jogador_id, "Poção", 10)
            print("Você comprou o item e retornou da loja.")
        elif escolha == "2":
            print("Você optou por não comprar nada e retornou da loja.")
        else:
            print("Opção inválida, retornando automaticamente...")
        
    def comprar_item(self, jogador_id, item, preco):
        """Processa a compra de um item deduzindo o ouro do jogador."""
        sucesso = self.persistencia.comprar_item(jogador_id, item, preco)
        if sucesso:
            print(f"{item} adquirido com sucesso!")
        else:
            print("Ouro insuficiente para a compra.")'''

    def salvar_progresso(self, jogador_id):
        
        partida_atual = self.persistencia.carregar_ultima_partida()
        if partida_atual:
            fase_atual = partida_atual["fase_atual"]
        else:
            fase_atual = 1

        jogador = self.persistencia.carregar_personagem(jogador_id)
        if not jogador:
            print("Jogador não encontrado para salvar o progresso.")
            return
        self.persistencia.atualizar_personagem_completo(jogador)
        print("Atributos do jogador atualizados.")

        nova_partida = Partida(jogador_id, fase_atual)
        self.persistencia.salvar_partida(nova_partida)
        print("Progresso salvo com sucesso!")
    
    def adicionar_atributo(self, jogador_id, atributo, quantidade):
        
        jogador = self.persistencia.carregar_personagem(jogador_id)
        if not jogador:
            print("Jogador não encontrado.")
            return

        if jogador["pontos_atributo"] < quantidade:
            print("Pontos insuficientes para aumentar esse atributo.")
            return

        self.persistencia.atualizar_atributo_personagem(jogador_id, atributo, quantidade)
        print(f"{jogador['nome']} aumentou {atributo} em {quantidade} pontos!")

    def criar_inimigo_para_fase(rpg_service, fase):
        base_enemy = rpg_service.persistencia.carregar_inimigo(1)
        if base_enemy is None:
            print("Inimigo base não encontrado!")
            return None
        bonus = fase - 1
        novo_hp = base_enemy["vida"] + (bonus * 10)
        novo_ataque = base_enemy["ataque"] + (bonus * 2)
        nova_defesa = base_enemy["defesa"] + (bonus * 1)
        inimigo = {
        "id": 1,
        "nome": base_enemy["nome"],
        "tipo": base_enemy["tipo"],
        "nivel": base_enemy["nivel"] + bonus,
        "vida": novo_hp,
        "max_hp": novo_hp,  
        "ataque": novo_ataque,
        "defesa": nova_defesa,
        "fase": fase
        }
        return inimigo