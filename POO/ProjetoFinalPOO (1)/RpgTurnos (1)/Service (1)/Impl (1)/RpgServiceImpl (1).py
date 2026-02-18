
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



    def verificar_derrota(self, jogador_id):
    
        personagem = self.persistencia.carregar_personagem(jogador_id)
        partida = self.persistencia.carregar_ultima_partida()
        
        if personagem and personagem["vida"] <= 0 and partida:
            nova_fase = max(1, partida["fase_atual"] - 1)
            
            # Atualiza a fase
            self.persistencia.atualizar_fase(jogador_id, nova_fase)
            
            # Restaura metade da vida do jogador
            vida_restaurada = 50  # Metade da vida máxima (100)
            self.persistencia.executar(
                "UPDATE personagens SET vida = ? WHERE id = ?",
                (vida_restaurada, jogador_id)
            )
            
            return True
        return False

    def aplicar_xp(self, jogador_id, xp):
    
        jogador = self.persistencia.carregar_personagem(jogador_id)
        if not jogador:
            return False

        nova_experiencia = jogador["experiencia"] + xp
        xp_necessario = jogador["nivel"] * 10
        subiu_nivel = False

        while nova_experiencia >= xp_necessario:
            nova_experiencia -= xp_necessario
            novo_nivel = jogador["nivel"] + 1
            novo_pontos_atributo = jogador["pontos_atributo"] + 5
            
            self.persistencia.banco.executar(
                "UPDATE personagens SET nivel = ?, experiencia = ?, pontos_atributo = ? WHERE id = ?",
                (novo_nivel, nova_experiencia, novo_pontos_atributo, jogador_id)
            )
            
            subiu_nivel = True
            jogador["nivel"] = novo_nivel
            jogador["pontos_atributo"] = novo_pontos_atributo
            xp_necessario = novo_nivel * 10

        if not subiu_nivel:
            self.persistencia.banco.executar(
                "UPDATE personagens SET experiencia = ? WHERE id = ?",
                (nova_experiencia, jogador_id)
            )

        return subiu_nivel

    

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

    def criar_inimigo_para_fase(self, fase):
        base_enemy = {
            "id": 1,
            "nome": "Inimigo Genérico",
            "tipo": "Normal",
            "nivel": fase,
            "vida": 30 + (fase * 10),
            "max_hp": 30 + (fase * 10),
            "ataque": 5 + (fase * 2),
            "defesa": 2 + fase,
            "forca": 5 + fase,
            "inteligencia": 5 + fase,
            "agilidade": 5 + fase,
            "fase": fase
        }
        return base_enemy