import os
from RpgTurnos.Service.Impl.RpgServiceImpl import RpgServiceImpl
from RpgTurnos.Persistencia.Impl.RpgPersistenciaImpl import RpgPersistenciaImpl
from RpgTurnos.Service.Impl.InimigoServiceImpl import InimigoServiceImpl

class RpgUI:
    def __init__(self):
        self.persistencia = RpgPersistenciaImpl()
        self.rpg_service = RpgServiceImpl(self.persistencia)
        self.jogador_atual = None
        self.partida_atual = None
    
    def limpar_tela(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def mostrar_titulo(self):
        print("====================================")
        print("          RPG POR TURNOS            ")
        print("====================================")
    
    def menu_principal(self):
        self.limpar_tela()
        self.mostrar_titulo()
        print("\nMENU PRINCIPAL:")
        print("1. Novo Jogo")
        print("2. Carregar Jogo")
        print("3. Sair")
        
        opcao = input("\nEscolha uma opção: ")
        
        if opcao == "1":
            self.novo_jogo()
        elif opcao == "2":
            self.carregar_jogo()
        elif opcao == "3":
            print("Até logo!")
            exit()
        else:
            input("Opção inválida! Pressione Enter para continuar...")
            self.menu_principal()
    
    def novo_jogo(self):
        self.limpar_tela()
        print("=== CRIAR NOVO PERSONAGEM ===")
        
        nome = input("Digite o nome do seu personagem: ")
        print("\nEscolha sua classe:")
        print("1. Guerreiro (Força +5, Vida +20)")
        print("2. Mago (Inteligência +5, Ataque Mágico +10)")
        print("3. Arqueiro (Agilidade +5, Precisão +10)")
        
        classe = input("\nEscolha sua classe (1-3): ")
        
        # Mapeia a escolha para o ID da classe
        classes = {"1": 1, "2": 2, "3": 3}
        if classe not in classes:
            print("Classe inválida!")
            return self.novo_jogo()
        
        self.rpg_service.criar_personagem(nome, classes[classe])
        self.jogador_atual = self.rpg_service.persistencia.carregar_personagem(1)  
        self.rpg_service.iniciar_partida(1)
        self.partida_atual = self.persistencia.carregar_ultima_partida()
        
        input("\nPersonagem criado com sucesso! Pressione Enter para começar sua aventura...")
        self.menu_jogo()
    
    def carregar_jogo(self):
        self.limpar_tela()
        print("=== CARREGAR JOGO ===")
        
        partida = self.rpg_service.carregar_partida()
        if partida:
            self.jogador_atual = self.rpg_service.persistencia.carregar_personagem(partida["jogador_id"])
            self.partida_atual = partida
            print(f"\nBem-vindo de volta, {self.jogador_atual['nome']}!")
            print(f"Fase atual: {self.partida_atual['fase_atual']}")
            input("\nPressione Enter para continuar sua aventura...")
            self.menu_jogo()
        else:
            input("\nNenhuma partida salva encontrada. Pressione Enter para voltar...")
            self.menu_principal()
    
    def menu_jogo(self):
        self.limpar_tela()
        self.mostrar_status_jogador()
        
        print("\nMENU DO JOGO:")
        print("1. Explorar (encontrar inimigos)")
        print("2. Loja")
        print("3. Melhorar Atributos")
        print("4. Salvar Jogo")
        print("5. Voltar ao Menu Principal")
        
        opcao = input("\nEscolha uma ação: ")
        
        if opcao == "1":
            self.explorar()
        elif opcao == "2":
            self.entrar_loja()
        elif opcao == "3":
            self.melhorar_atributos()
        elif opcao == "4":
            self.salvar_jogo()
        elif opcao == "5":
            self.menu_principal()
        else:
            input("Opção inválida! Pressione Enter para continuar...")
            self.menu_jogo()
    
    def mostrar_status_jogador(self):
        if not self.jogador_atual:
            return
        
        print("\nSTATUS DO PERSONAGEM:")
        print(f"Nome: {self.jogador_atual['nome']}")
        print(f"Classe: {self.jogador_atual['classe_id']}")
        print(f"Nível: {self.jogador_atual['nivel']}")
        print(f"Experiência: {self.jogador_atual['experiencia']}/{self.jogador_atual['nivel'] * 10}")
        print(f"Vida: {self.jogador_atual['vida']}/100")
        print(f"Ataque: {self.jogador_atual['ataque']}")
        print(f"Defesa: {self.jogador_atual['defesa']}")
        print(f"Força: {self.jogador_atual['forca']}")
        print(f"Inteligência: {self.jogador_atual['inteligencia']}")
        print(f"Agilidade: {self.jogador_atual['agilidade']}")
        print(f"Ouro: {self.jogador_atual['ouro']}")
        print(f"Pontos de Atributo: {self.jogador_atual['pontos_atributo']}")
        

    
    def explorar(self):
        self.limpar_tela()
        print("=== EXPLORANDO ===")
        
        inimigo = self.rpg_service.criar_inimigo_para_fase(self.partida_atual['fase_atual'])
        
        print(f"\nVocê encontrou um {inimigo['nome']} nível {inimigo['nivel']}!")
        print(f"Vida: {inimigo['vida']} | Ataque: {inimigo['ataque']} | Defesa: {inimigo['defesa']}")
        
        input("\nPressione Enter para iniciar o combate...")
        self.combate(inimigo)
    
    def combate(self, inimigo):
        self.limpar_tela()
        print("=== COMBATE ===")
        
        while True:
            print(f"\n{self.jogador_atual['nome']}: {self.jogador_atual['vida']}/100 HP")
            print(f"{inimigo['nome']}: {inimigo['vida']}/{inimigo['max_hp']} HP")
            
            print("\n1. Atacar")
            print("2. Usar Habilidade Especial")
            print("3. Tentar Fugir")
            
            opcao = input("\nEscolha sua ação: ")
            
            if opcao == "1":
                dano = max(self.jogador_atual['ataque'] - inimigo['defesa'] // 2, 1)
                inimigo['vida'] -= dano
                print(f"\nVocê atacou o {inimigo['nome']} e causou {dano} de dano!")
                
                if inimigo['vida'] <= 0:
                    print(f"\nVocê derrotou o {inimigo['nome']}!")
                    calculo = InimigoServiceImpl()
                    xp_ganho = calculo.calcular_xp_ganho(inimigo, self.jogador_atual)
                    print(xp_ganho)
                    self.rpg_service.aplicar_xp(self.jogador_atual['id'], xp_ganho)
                    self.jogador_atual = self.rpg_service.persistencia.carregar_personagem(self.jogador_atual['id'])
                    input("\nPressione Enter para continuar...")
                    self.rpg_service.avancar_fase(self.jogador_atual['id'])
                    self.menu_jogo()
                    return
                
                dano_inimigo = max(inimigo['ataque'] - self.jogador_atual['defesa'] // 2, 1)
                self.jogador_atual['vida'] -= dano_inimigo
                print(f"O {inimigo['nome']} contra-atacou e causou {dano_inimigo} de dano!")
                
                if self.jogador_atual['vida'] <= 0:
                    print("\nVocê foi derrotado!")
                    self.rpg_service.verificar_derrota(self.jogador_atual['id'])
                    input("\nPressione Enter para continuar...")
                    self.menu_jogo()
                    return
                
                input("\nPressione Enter para continuar o combate...")
                self.limpar_tela()
            
            elif opcao == "2":
                print('Não implementado ainda...')
                '''dano_especial = self.rpg_service.usar_habilidade_especial(self.jogador_atual)
                inimigo['vida'] -= dano_especial
                print(f"\nVocê usou uma habilidade especial e causou {dano_especial} de dano!")
                
                # Verifica se inimigo morreu
                if inimigo['vida'] <= 0:
                    print(f"\nVocê derrotou o {inimigo['nome']}!")
                    xp_ganho = self.rpg_service.calcular_xp_ganho(inimigo, self.jogador_atual)
                    self.rpg_service.aplicar_xp(self.jogador_atual['id'], xp_ganho)
                    self.jogador_atual = self.rpg_service.persistencia.carregar_personagem(self.jogador_atual['id'])
                    input("\nPressione Enter para continuar...")
                    self.rpg_service.avancar_fase(self.jogador_atual['id'])
                    self.menu_jogo()
                    return
                
                # Inimigo contra-ataca
                dano_inimigo = max(inimigo['ataque'] - self.jogador_atual['defesa'] // 2, 1)
                self.jogador_atual['vida'] -= dano_inimigo
                print(f"O {inimigo['nome']} contra-atacou e causou {dano_inimigo} de dano!")
                
                # Verifica se jogador morreu
                if self.jogador_atual['vida'] <= 0:
                    print("\nVocê foi derrotado!")
                    self.rpg_service.verificar_derrota(self.jogador_atual['id'])
                    input("\nPressione Enter para continuar...")
                    self.menu_jogo()
                    return
                
                input("\nPressione Enter para continuar o combate...")
                self.limpar_tela()
            '''
            elif opcao == "3":
                # Tentar fugir
                chance_fuga = 0.4 + (self.jogador_atual['agilidade'] / 100)
                if random.random() < chance_fuga:
                    print("\nVocê conseguiu fugir!")
                    input("\nPressione Enter para continuar...")
                    self.menu_jogo()
                    return
                else:
                    print("\nVocê não conseguiu fugir!")
                    # Inimigo ataca
                    dano_inimigo = max(inimigo['ataque'] - self.jogador_atual['defesa'] // 2, 1)
                    self.jogador_atual['vida'] -= dano_inimigo
                    print(f"O {inimigo['nome']} atacou e causou {dano_inimigo} de dano!")
                    
                    # Verifica se jogador morreu
                    if self.jogador_atual['vida'] <= 0:
                        print("\nVocê foi derrotado!")
                        self.rpg_service.verificar_derrota(self.jogador_atual['id'])
                        input("\nPressione Enter para continuar...")
                        self.menu_jogo()
                        return
                    
                    input("\nPressione Enter para continuar o combate...")
                    self.limpar_tela()
            
            else:
                input("Opção inválida! Pressione Enter para continuar...")
                self.limpar_tela()
    
    def entrar_loja(self):
        self.limpar_tela()
        print("=== LOJA ===")
        print(f"\nOuro disponível: {self.jogador_atual['ouro']}")
        
        itens_loja = [
            {"nome": "Poção de Vida", "preco": 10, "efeito": "Restaura 50 HP"},
            {"nome": "Poção de Força", "preco": 15, "efeito": "+2 Força permanente"},
            {"nome": "Armadura Melhorada", "preco": 25, "efeito": "+5 Defesa"}
        ]
        
        for idx, item in enumerate(itens_loja, 1):
            print(f"{idx}. {item['nome']} - {item['preco']} ouro ({item['efeito']})")
        
        print(f"{len(itens_loja)+1}. Voltar")
        
        opcao = input("\nEscolha um item para comprar: ")
        
        try:
            opcao = int(opcao)
            if opcao == len(itens_loja)+1:
                self.menu_jogo()
                return
            elif 1 <= opcao <= len(itens_loja):
                item = itens_loja[opcao-1]
                if self.jogador_atual['ouro'] >= item['preco']:
                    self.jogador_atual['ouro'] -= item['preco']
                    # Aplicar efeitos do item
                    if item['nome'] == "Poção de Vida":
                        self.jogador_atual['vida'] = min(self.jogador_atual['vida'] + 50, 100)
                    elif item['nome'] == "Poção de Força":
                        self.jogador_atual['forca'] += 2
                    elif item['nome'] == "Armadura Melhorada":
                        self.jogador_atual['defesa'] += 5
                    
                    print(f"\nVocê comprou {item['nome']}!")
                    print(f"Ouro restante: {self.jogador_atual['ouro']}")
                else:
                    print("\nOuro insuficiente!")
            else:
                print("\nOpção inválida!")
        except ValueError:
            print("\nEntrada inválida!")
        
        input("\nPressione Enter para continuar...")
        self.entrar_loja()
    
    def melhorar_atributos(self):
        self.limpar_tela()
        print("=== MELHORAR ATRIBUTOS ===")
        print(f"\nPontos disponíveis: {self.jogador_atual['pontos_atributo']}")
        
        print("\nAtributos:")
        print(f"1. Força: {self.jogador_atual['forca']}")
        print(f"2. Inteligência: {self.jogador_atual['inteligencia']}")
        print(f"3. Agilidade: {self.jogador_atual['agilidade']}")
        print("4. Voltar")
        
        opcao = input("\nEscolha um atributo para melhorar: ")
        
        if opcao == "4":
            self.menu_jogo()
            return
        
        if self.jogador_atual['pontos_atributo'] <= 0:
            print("\nVocê não tem pontos de atributo disponíveis!")
            input("\nPressione Enter para continuar...")
            self.melhorar_atributos()
            return
        
        quantidade = input("Quantos pontos deseja adicionar? (1-5): ")
        
        try:
            quantidade = int(quantidade)
            if quantidade < 1 or quantidade > 5:
                raise ValueError
        except ValueError:
            print("\nQuantidade inválida!")
            input("\nPressione Enter para continuar...")
            self.melhorar_atributos()
            return
        
        if quantidade > self.jogador_atual['pontos_atributo']:
            print("\nVocê não tem pontos suficientes!")
            input("\nPressione Enter para continuar...")
            self.melhorar_atributos()
            return
        
        if opcao == "1":
            self.jogador_atual['forca'] += quantidade
            self.jogador_atual['ataque'] += quantidade  # Força aumenta ataque
        elif opcao == "2":
            self.jogador_atual['inteligencia'] += quantidade
        elif opcao == "3":
            self.jogador_atual['agilidade'] += quantidade
        else:
            print("\nAtributo inválido!")
            input("\nPressione Enter para continuar...")
            self.melhorar_atributos()
            return
        
        self.jogador_atual['pontos_atributo'] -= quantidade
        print(f"\nAtributo aumentado com sucesso!")
        input("\nPressione Enter para continuar...")
        self.melhorar_atributos()
    
    def salvar_jogo(self):
        self.limpar_tela()
        print("=== SALVAR JOGO ===")
        
        self.rpg_service.salvar_progresso(self.jogador_atual['id'])
        print("\nJogo salvo com sucesso!")
        input("\nPressione Enter para continuar...")
        self.menu_jogo()

# Ponto de entrada do jogo
if __name__ == "__main__":
    import random
    game = RpgUI()
    game.menu_principal()