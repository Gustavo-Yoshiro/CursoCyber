import pygame
import random
import sys
import os
from RpgTurnos.Persistencia.Impl.BancoDeDados import BancoDeDados
from RpgTurnos.Persistencia.Impl.RpgPersistenciaImpl import RpgPersistenciaImpl
from RpgTurnos.Service.Impl.RpgServiceImpl import RpgServiceImpl
from RpgTurnos.Service.Impl.InimigoServiceImpl import InimigoServiceImpl
from RpgTurnos.Persistencia.Entidade.Jogador import Jogador
from RpgTurnos.Persistencia.Entidade.Inimigo import Inimigo

def load_spritesheet(path, frame_width, frame_height):
    try:
        sheet = pygame.image.load(path).convert_alpha()
    except pygame.error:
        print(f"Erro ao carregar imagem: {path}")
        return []

    sheet_width = sheet.get_width()
    num_frames = sheet_width // frame_width

    if frame_width * num_frames > sheet_width:
        num_frames -= 1

    frames = []
    for i in range(num_frames):
        rect = pygame.Rect(i * frame_width, 0, frame_width, frame_height)

        if rect.right <= sheet_width:
            frame = sheet.subsurface(rect)

            # Obtém tamanho original e reduz 40 pixels
            orig_width, orig_height = frame.get_size()
            new_width = orig_width +200
            new_height = orig_height + 200
            # Aplica a redução de tamanho
            frame = pygame.transform.scale(frame, (new_width, new_height))
            frames.append(frame)
        else:
            print(f"Frame {i} fora da área da imagem, ignorado.")

    return frames

def esperar_clique():
    esperando = True
    while esperando:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:  # Permite fechar o jogo
                pygame.quit()
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:  # Detecta clique do mouse
                esperando = False


# Configurar caminhos para imagens
def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# Classe Button aprimorada
class Button:
    def __init__(self, surface, x, y, image=None, size_x=None, size_y=None, 
                 text=None, font=None, text_color=(255, 255, 255)):
        self.surface = surface
        self.x = x
        self.y = y
        self.text = text
        self.font = font or pygame.font.SysFont(None, 30)
        self.text_color = text_color
        self.clicked = False
        
        if image:
            if size_x and size_y:
                self.image = pygame.transform.scale(image, (size_x, size_y))
            else:
                self.image = image
            self.rect = self.image.get_rect(topleft=(x, y))
        else:
            self.image = None
            self.rect = pygame.Rect(x, y, 200, 50)  # Área clicável invisível
    
    def draw(self):
        action = False
        pos = pygame.mouse.get_pos()
        
        # Verifica se o mouse está sobre o botão (área invisível)
        if self.rect.collidepoint(pos):
            if pygame.mouse.get_pressed()[0] and not self.clicked:
                action = True
                self.clicked = True
        
        if not pygame.mouse.get_pressed()[0]:
            self.clicked = False

        if self.image:
            self.surface.blit(self.image, (self.x, self.y))
        
        # Apenas desenha o texto, sem fundo
        if self.text:
            text_surf = self.font.render(self.text, True, self.text_color)
            text_rect = text_surf.get_rect(center=self.rect.center)
            self.surface.blit(text_surf, text_rect)
        
        return action
# Inicialização do Pygame
pygame.init()
clock = pygame.time.Clock()
fps = 60

# Configuração da janela
bottom_panel = 150
screen_width = 800
screen_height = 400 + bottom_panel
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("RPG Battle")

# Variáveis globais de estado
game_state = "MAIN_MENU"  # "MAIN_MENU", "PLAYER_MENU", "BATTLE", "SHOP", "ATTRIBUTES"
current_fighter = 1
action_cooldown = 0
game_over = 0
clicked = False
player_id = 1  # ID do jogador
new_game_created = False

# Integração com persistência e service
db = BancoDeDados()
persistencia = RpgPersistenciaImpl()
rpg_service = RpgServiceImpl(persistencia)
inimigo_service = InimigoServiceImpl()

# Inicializar jogador e partida
jogador = None
partida_data = None

# Fontes e cores
font = pygame.font.SysFont('Arial', 20)
medium_font = pygame.font.SysFont('Arial', 24)
big_font = pygame.font.SysFont('Arial', 36)
title_font = pygame.font.SysFont('Arial', 48, bold=True)

red = (220, 60, 60)
green = (60, 220, 60)
blue = (60, 100, 220)
dark_blue = (40, 60, 120)
light_blue = (100, 150, 255)
black = (30, 30, 30)
white = (240, 240, 240)
gold = (255, 215, 0)
panel_bg = (50, 50, 50, 180)
bt_color = (30, 30, 60)

# Carregar imagens
def load_image(path, scale=1):
    try:
        img = pygame.image.load(resource_path(path)).convert_alpha()
        if scale != 1:
            img = pygame.transform.scale(img, (int(img.get_width() * scale), int(img.get_height() * scale)))
        return img
    except:
        # Retornar uma imagem de fallback se o carregamento falhar
        fallback = pygame.Surface((100, 100))
        fallback.fill((100, 100, 200))
        return fallback
    

idle_frames = load_spritesheet("RpgTurnos/img/Knight/Knight_1/Idle.png", 128, 128)
attack_frames = load_spritesheet("RpgTurnos/img/Knight/Knight_1/Attack 1.png", 128, 128)
hurt_frames = load_spritesheet("RpgTurnos/img/Knight/Knight_1/Hurt.png", 128, 128)
death_frames = load_spritesheet("RpgTurnos/img/Knight/Knight_1/Dead.png", 128, 128)

animation_list = [idle_frames, attack_frames, hurt_frames, death_frames]

skeleton_idle_frames = load_spritesheet("RpgTurnos/img/Bandit/Skeleton_Warrior/Idle.png", 128, 128)
skeleton_attack_frames = load_spritesheet("RpgTurnos/img/Bandit/Skeleton_Warrior/Attack_1.png", 128, 128)
skeleton_hurt_frames = load_spritesheet("RpgTurnos/img/Bandit/Skeleton_Warrior/Hurt.png", 128, 128)
skeleton_death_frames = load_spritesheet("RpgTurnos/img/Bandit/Skeleton_Warrior/Dead.png", 128, 128)

# Lista de animações do Skeleton Warrior
skeleton_animation_list = [skeleton_idle_frames, skeleton_attack_frames, skeleton_hurt_frames, skeleton_death_frames]
for i in range(len(skeleton_animation_list)):
    for j in range(len(skeleton_animation_list[i])):
        skeleton_animation_list[i][j] = pygame.transform.flip(skeleton_animation_list[i][j], True, False)
    
loja_img = pygame.image.load('RpgTurnos/img/Background/loja.png').convert_alpha()
loja_img = pygame.transform.scale(loja_img, (800, 550))

menu_img = pygame.image.load('RpgTurnos/img/Background/menu.png').convert_alpha()
menu_img = pygame.transform.scale(menu_img, (800, 550))

background_img = pygame.image.load('RpgTurnos/img/Background/background.png').convert_alpha()
background_img = pygame.transform.scale(background_img, (800, 400))


panel_img = load_image('RpgTurnos/img/Icons/panel.png')

potion_img = pygame.image.load('RpgTurnos/img/Icons/potion.png').convert_alpha()
restart_img = pygame.image.load('RpgTurnos/img/Icons/restart.png').convert_alpha()
victory_img = pygame.image.load('RpgTurnos/img/Icons/victory.png').convert_alpha()
defeat_img = pygame.image.load('RpgTurnos/img/Icons/defeat.png').convert_alpha()
sword_img = pygame.image.load('RpgTurnos/img/Icons/sword.png').convert_alpha()
back_img = pygame.image.load('RpgTurnos/img/Icons/back.png').convert_alpha()
next_img = pygame.image.load('RpgTurnos/img/Icons/next.png').convert_alpha()

# Funções auxiliares
def draw_text(text, font, color, x, y, centered=False):
    text_surf = font.render(text, True, color)
    if centered:
        text_rect = text_surf.get_rect(center=(x, y))
        screen.blit(text_surf, text_rect)
    else:
        screen.blit(text_surf, (x, y))

def draw_bg():
    screen.blit(background_img, (0, 0))

def draw_panel():
    screen.blit(panel_img, (0, screen_height - bottom_panel))

def draw_player_menu():
    draw_bg()
    draw_panel()
    
    # Mostrar status do jogador
    pygame.draw.rect(screen, (30, 30, 60, 200), (150, 10, 500, 180), border_radius=10)  # Subindo mais 20px
    draw_text(f"Nome: {jogador.getNome()}", font, white, 170, 30)  # Subindo mais 20px
    draw_text(f"Nível: {jogador.getNivel()} | XP: {jogador.getExperiencia()}/{jogador.getNivel() * 10}", font, white, 170, 60)  
    draw_text(f"Vida: {jogador.getVida()}/100 | Ataque: {jogador.getAtaque()}", font, white, 170, 90)  
    draw_text(f"Defesa: {jogador.getDefesa()} | Força: {jogador.getForca()}", font, white, 170, 120)  
    draw_text(f"Inteligência: {jogador.getInteligencia()} | Agilidade: {jogador.getAgilidade()}", font, white, 170, 150)  
    if partida_data:
        draw_text(f"Fase Atual: {partida_data['fase_atual']}", font, black, screen_width//2, 200, centered=True)  # Subindo mais 30px

# Classe Fighter adaptada para usar a classe Inimigo
class Fighter:
    def __init__(self, x, y, character,animations):
        self.character = character
        self.name = character.getNome()
        self.max_hp = character.getVida()
        self.hp = character.getVida()
        self.strength = character.getForca()
        self.defense = character.getDefesa()
        self.agility = character.getAgilidade()
        self.alive = True
        self.rect = pygame.Rect(x, y, 100, 100)
        self.id = character.get_id() if hasattr(character, 'get_id') else None
        self.animations = animations  # Lista de animações carregadas
        self.action = 0  # 0 = idle, 1 = ataque, 2 = dano, 3 = morte
        self.frame_index = 0
        self.update_time = pygame.time.get_ticks()
        self.animation_cooldown = 100
        self.x = x
        self.y = y
    
    def attack(self, target):
        # Cálculo de dano usando a lógica do projeto
        base_damage = self.strength
        defense_reduction = target.defense // 2
        damage = max(base_damage - defense_reduction, 1)
        
        # Chance de acerto crítico
        crit_chance = min(self.agility / 100, 0.3)
        if random.random() < crit_chance:
            damage = int(damage * 1.5)
            color = gold
        else:
            color = red
            
        target.hp -= damage
        return damage, color
    
    # Na classe Fighter:
    def get_current_image(self):
        if (self.action < len(self.animations) and 
            self.frame_index < len(self.animations[self.action]) and 
            self.animations[self.action][self.frame_index]):
            return self.animations[self.action][self.frame_index]
        return None
        

    def update_animation(self):
        current_time = pygame.time.get_ticks()
        if current_time - self.update_time > self.animation_cooldown:
            self.update_time = current_time
            self.frame_index += 1
            if self.frame_index >= len(self.animations[self.action]):
                if self.action == 3:  # Se morrer, permanece no último frame
                    self.frame_index = len(self.animations[self.action]) - 1
                else:
                    self.action = 0  # Volta para idle depois da ação
                    self.frame_index = 0



class HealthBar:
    def __init__(self, x, y, hp, max_hp):
        self.x = x
        self.y = y
        self.hp = hp
        self.max_hp = max_hp
        self.width = 150
        self.height = 20
        
    def draw(self, hp):
        self.hp = hp
        ratio = self.hp / self.max_hp
        pygame.draw.rect(screen, red, (self.x, self.y, self.width, self.height))
        pygame.draw.rect(screen, green, (self.x, self.y, self.width * ratio, self.height))
        draw_text(f"{self.hp}/{self.max_hp}", font, white, self.x + self.width + 10, self.y)

class DamageText(pygame.sprite.Sprite):
    def __init__(self, x, y, damage, colour):
        super().__init__()
        self.image = font.render(str(damage), True, colour)
        self.rect = self.image.get_rect(center=(x, y))
        self.counter = 0
        
    def update(self):
        self.rect.y -= 1
        self.counter += 1
        if self.counter > 30:
            self.kill()

damage_text_group = pygame.sprite.Group()

# Função para iniciar batalha usando as classes do projeto
def iniciar_batalha():
    global player_fighter, enemies, player_health_bar, enemy_health_bars
    action_cooldown = 0
    current_fighter = 1
    game_over = 0
    clicked = False
    
    # Criar fighter para o jogador
    player_fighter = Fighter(80, 50, jogador,animation_list)
    player_health_bar = HealthBar(100, screen_height - bottom_panel + 40, 
                                 jogador.getVida(), jogador.getVida())
    
    # Criar inimigos para a fase
    enemies = []
    enemy_health_bars = []
    fase = partida_data['fase_atual']
    num_enemies = 2
    
    for i in range(num_enemies):
        # Criar inimigo usando o serviço
        inimigo_data = rpg_service.criar_inimigo_para_fase(fase)
        inimigo = Inimigo(
            nome=inimigo_data['nome'],
            tipo=inimigo_data['tipo'],
            nivel=inimigo_data['nivel'],
            vida=inimigo_data['vida'],
            ataque=inimigo_data['ataque'],
            defesa=inimigo_data['defesa'],
            forca=inimigo_data['forca'],
            inteligencia=inimigo_data['inteligencia'],
            agilidade=inimigo_data['agilidade'],
            fase=fase
        )
        
        x_pos = 390 + i * 150
        enemy = Fighter(x_pos, 50, inimigo,skeleton_animation_list)
        enemies.append(enemy)
        
        # Criar barra de vida
        health_bar = HealthBar(x_pos + 50, screen_height - bottom_panel + 40 + i*60, 
                              inimigo.getVida(), inimigo.getVida())
        enemy_health_bars.append(health_bar)
        
    
    return player_fighter, enemies

# Inicializar variáveis de batalha
player_fighter = None
enemies = []
player_health_bar = None
enemy_health_bars = []

# Criar botões
# Menu Principal
start_game_btn = Button(screen, screen_width//2 - 100, 250, text="Iniciar Jogo", 
                        font=medium_font, text_color=white)
load_game_btn = Button(screen, screen_width//2 - 100, 320, text="Carregar Jogo", 
                      font=medium_font, text_color=white)
exit_btn = Button(screen, screen_width//2 - 100, 390, text="Sair", 
                 font=medium_font, text_color=white)

# Menu do Jogador
# Tamanho do botão
button_width, button_height = 180, 40
space_x = 240  # Reduzindo levemente para evitar que fiquem muito colados na borda
space_y = 10   # Mantendo o espaçamento vertical ideal

# Ajuste na posição dos botões da direita para afastá-los um pouco da borda
offset_right = 20  # Puxando os botões da direita levemente para dentro

battle_btn = Button(screen, screen_width//2 - button_width - space_x//2, screen_height - 125, text="Iniciar Batalha",
                    font=medium_font, text_color=white)
shop_btn = Button(screen, screen_width//2 + space_x//2 - offset_right, screen_height - 125, text="Loja",
                  font=medium_font, text_color=white)

attributes_btn = Button(screen, screen_width//2 - button_width - space_x//2, screen_height - 65, text="Melhorar Atributos",
                        font=medium_font, text_color=white)
save_exit_btn = Button(screen, screen_width//2 + space_x//2 - offset_right, screen_height - 65, text="Salvar e Voltar",
                       font=medium_font, text_color=white)
# Batalha
potion_btn = Button(screen, 100, screen_height - bottom_panel + 70, potion_img, 64, 64)
restart_btn = Button(screen, screen_width//2 - 60, screen_height//2 + 50, restart_img, 120, 60)
next_btn = Button(screen, screen_width//2- 100, screen_height//2 + 50, text="NEXT",font=big_font,text_color=green)
back_btn = Button(screen, 50, 50, back_img, 50, 50)

# Loja
potion_shop_btn = Button(screen, screen_width//2 - 200, 200, text="Poção de Vida (10 ouro)", 
                        font=font, text_color=white)
strength_potion_btn = Button(screen, screen_width//2 - 200, 260, text="Poção de Força (15 ouro)", 
                            font=font, text_color=white)
armor_btn = Button(screen, screen_width//2 - 200, 320, text="Armadura Melhorada (25 ouro)", 
                  font=font, text_color=white)

# Atributos
strength_btn = Button(screen, screen_width//2 - 200, 200, 
                     text=f"Força: ", 
                     font=font, text_color=white)
intelligence_btn = Button(screen, screen_width//2 - 200, 260, 
                         text=f"Inteligência: ", 
                         font=font, text_color=white)
agility_btn = Button(screen, screen_width//2 - 200, 320, 
                    text=f"Agilidade: ", 
                    font=font, text_color=white)

# Função para criar novo jogo
def criar_novo_jogo():
    global jogador, partida_data, new_game_created
    
    # Criar novo personagem
    nome = "Herói"  # Poderia pedir ao jogador
    classe_id = 1    # Guerreiro como padrão
    rpg_service.criar_personagem(nome, classe_id)
    
    # Carregar dados do jogador
    id = persistencia.buscar_ultimo()
    player_data = persistencia.carregar_personagem(id)
    if player_data:
        jogador = Jogador(
            x=0, y=0,
            nome=player_data['nome'],
            classe=player_data['classe_id'],
            nivel=player_data['nivel'],
            vida=player_data['vida'],
            ataque=player_data['ataque'],
            defesa=player_data['defesa'],
            experiencia=player_data['experiencia'],
            pontos_atributo=player_data['pontos_atributo'],
            forca=player_data['forca'],
            inteligencia=player_data['inteligencia'],
            agilidade=player_data['agilidade'],
            ouro=player_data['ouro']
        )
    
    # Iniciar nova partida
    rpg_service.iniciar_partida(player_id)
    partida_data = persistencia.carregar_ultima_partida()
    new_game_created = True

# Função para carregar jogo
def carregar_jogo():
    global jogador, partida_data
    
    # Carregar dados do jogador
    player_data = persistencia.carregar_personagem(player_id)
    if player_data:
        jogador = Jogador(
            x=0, y=0,
            nome=player_data['nome'],
            classe=player_data['classe_id'],
            nivel=player_data['nivel'],
            vida=player_data['vida'],
            ataque=player_data['ataque'],
            defesa=player_data['defesa'],
            experiencia=player_data['experiencia'],
            pontos_atributo=player_data['pontos_atributo'],
            forca=player_data['forca'],
            inteligencia=player_data['inteligencia'],
            agilidade=player_data['agilidade'],
            ouro=player_data['ouro']
        )
    
    # Carregar partida
    partida_data = persistencia.carregar_ultima_partida()

# Loop principal
running = True
frame_index = 0
frame_timer = 0
frame_duration = 100
while running:
    
    dt = clock.tick(fps)
    
    # Menu Principal
    if game_state == "MAIN_MENU":
        screen.blit(menu_img, (0, 0))
        draw_text("RPG BATTLE", title_font, gold, screen_width//2, 100, centered=True)
        
        if start_game_btn.draw():
            criar_novo_jogo()
            game_state = "PLAYER_MENU"
            
        if load_game_btn.draw():
            carregar_jogo()
            if jogador:
                game_state = "PLAYER_MENU"
            else:
                # Se não houver jogo para carregar, criar um novo
                criar_novo_jogo()
                game_state = "PLAYER_MENU"
            
        if exit_btn.draw():
            running = False
    
    # Menu do Jogador
    elif game_state == "PLAYER_MENU" and jogador:
        draw_player_menu()
        
        # Atualiza a animação do personagem
        frame_timer += dt
        if frame_timer >= frame_duration:
            frame_timer = 0
            frame_index = (frame_index + 1) % len(idle_frames)  # Usa os frames de idle

        orig_width, orig_height = idle_frames[frame_index].get_size()

        
        new_width = orig_width 
        new_height = orig_height 
        

        # Aplica a escala mínima
        scaled_image = pygame.transform.scale(idle_frames[frame_index], (new_width, new_height))


        
        screen.blit(scaled_image, (320, 50))

        
        if battle_btn.draw():
            player_fighter, enemies = iniciar_batalha()
            game_state = "BATTLE"
            
        if shop_btn.draw():
            game_state = "SHOP"
            
        if attributes_btn.draw():
            game_state = "ATTRIBUTES"
            
        if save_exit_btn.draw():
            rpg_service.salvar_progresso(player_id)
            save_exit_btn.text = "Salvo!"
            save_exit_btn.draw()
            pygame.display.update()
            pygame.time.delay(500)
            save_exit_btn.text = "Salvar e Voltar"
            game_state = "MAIN_MENU"
    
    # Tela de batalha
    elif game_state == "BATTLE" and jogador:
        draw_bg()
        draw_panel()
        
        
        
        # Desenhar barras de vida
        if player_health_bar:
            player_health_bar.draw(player_fighter.hp)
        for i, health_bar in enumerate(enemy_health_bars):
            if i < len(enemies):
                health_bar.draw(enemies[i].hp)
        
        # Desenhar textos de dano
        damage_text_group.update()
        damage_text_group.draw(screen)
        
        # Controles de batalha
        attack = False
        potion = False
        target = None
        pygame.mouse.set_visible(True)
        pos = pygame.mouse.get_pos()
    

        # Na lógica de clique:
        for enemy in enemies:
            if enemy.alive:
                # Obter a imagem atual para calcular o rect
                current_image = enemy.get_current_image()
                if current_image:
                    enemy_rect = current_image.get_rect(topleft=(enemy.x, enemy.y))
                    if enemy_rect.collidepoint(pos):
                        # Lógica de clique
                        pygame.mouse.set_visible(False)
                        #show sword in place of mouse cursor
                        screen.blit(sword_img, pos)
                        if pygame.mouse.get_pressed()[0] and not clicked:
                            attack = True
                            target = enemy
                            clicked = True

        # Reset do clique para evitar múltiplos ataques indesejados
        if pygame.mouse.get_pressed()[0] == 0:
            clicked = False
            
        if potion_btn.draw():
            potion = True
        
        # Lógica de batalha
        if game_over == 0:
            # Atualizar animações
            player_fighter.update_animation()
            for enemy in enemies:
                enemy.update_animation()

            # Turno do jogador
            if player_fighter.alive and current_fighter == 1:
                action_cooldown += 1
                if action_cooldown >= 1:
                    if attack and target is not None:
                        # Ataque do jogador
                        player_fighter.action = 1
                        player_fighter.frame_index = 0
                        damage, color = player_fighter.attack(target)

                        dt = DamageText(target.rect.centerx, target.rect.y, str(damage), color)
                        damage_text_group.add(dt)

                        # Verifica morte do inimigo
                        if target.hp <= 0:
                            target.alive = False
                            target.action = 3
                            target.frame_index = 0

                            xp_ganho = inimigo_service.calcular_xp_ganho(
                                {
                                    "nivel": target.character.getNivel(),
                                    "fase": partida_data["fase_atual"],
                                    "vida": target.max_hp,
                                    "ataque": target.strength,
                                    "defesa": target.defense,
                                },
                                {
                                    "nivel": jogador.getNivel(),
                                    "vida": jogador.getVida(),
                                    "ataque": jogador.getAtaque(),
                                    "defesa": jogador.getDefesa(),
                                },
                            )
                            rpg_service.aplicar_xp(player_id, xp_ganho)
                            jogador.setExperiencia(jogador.getExperiencia() + xp_ganho)

                            ouro_ganho = random.randint(5, 15)
                            jogador.setOuro(jogador.getOuro() + ouro_ganho)
                            persistencia.banco.executar(
                                "UPDATE personagens SET ouro = ? WHERE id = ?",
                                (jogador.getOuro(), player_id),
                            )

                        

                        current_fighter += 1
                        action_cooldown = 0
                        attack = False  # Resetar ação do jogador


                    elif potion:
                        if jogador.getVida() < 100:
                            heal = min(30, 100 - jogador.getVida())
                            jogador.setVida(jogador.getVida() + heal)
                            player_fighter.hp = jogador.getVida()

                            persistencia.banco.executar(
                                "UPDATE personagens SET vida = ? WHERE id = ?",
                                (jogador.getVida(), player_id),
                            )

                            dt = DamageText(player_fighter.rect.centerx, player_fighter.rect.y, str(heal), green)
                            damage_text_group.add(dt)

                            current_fighter += 1
                            action_cooldown = 0
                            potion = False  # Resetar ação do jogador

            elif not player_fighter.alive:
                game_over = -1  # Jogador morreu

            # Turno dos inimigos
            for idx, enemy in enumerate(enemies):
                if current_fighter == 2 + idx:
                    if not enemy.alive:
                        current_fighter += 1  # Pular inimigo morto
                    else:
                        action_cooldown += 1
                        if action_cooldown >= 60:
                            enemy.action = 1
                            enemy.frame_index = 0
                            damage, color = enemy.attack(player_fighter)
                            jogador.setVida(player_fighter.hp)

                            if player_fighter.hp <= 0:
                                player_fighter.alive = False
                                player_fighter.action = 3

                            dt = DamageText(player_fighter.rect.centerx, player_fighter.rect.y, str(damage), color)
                            damage_text_group.add(dt)

                            current_fighter += 1
                            action_cooldown = 0

            # Final da rodada: reinicia para o jogador
            if current_fighter > 1 + len(enemies):
                current_fighter = 1

        # Renderizar os personagens no tamanho original
        screen.blit(
            player_fighter.animations[player_fighter.action][player_fighter.frame_index],
            player_fighter.rect,
        )

        for enemy in enemies:
            screen.blit(enemy.animations[enemy.action][enemy.frame_index], enemy.rect)

            # Verificar fim de batalha
            if all(not enemy.alive for enemy in enemies):
                game_over = 1
                player_fighter.hp = 100

            if not player_fighter.alive:
                game_over = -1
                player_fighter.hp = 100

        # Atualizar animações antes de desenhar
        player_fighter.update_animation()
        for enemy in enemies:
            enemy.update_animation()

        # Desenhar jogador e inimigos
        screen.blit(player_fighter.animations[player_fighter.action][player_fighter.frame_index], player_fighter.rect)
        for enemy in enemies:
            screen.blit(enemy.animations[enemy.action][enemy.frame_index], enemy.rect)
                
        # Resultado da batalha
        if game_over != 0:
            if game_over == 1:
                screen.blit(victory_img, (screen_width//2 - victory_img.get_width()//2, 50))
                
                
                esperar_clique()
                
                # Avançar para próxima fase
                nova_fase = partida_data['fase_atual'] + 1
                rpg_service.avancar_fase(player_id)
                partida_data['fase_atual'] = nova_fase
                
            elif game_over == -1:
                screen.blit(defeat_img, (screen_width//2 - defeat_img.get_width()//2, 50))
                draw_text("Derrota! Clique para voltar", big_font, red, 
                         screen_width//2, screen_height//2 + 50, centered=True)
                
                # Tratar derrota
                rpg_service.verificar_derrota(player_id)
            
            if next_btn.draw():
                game_state = "PLAYER_MENU"
                game_over = 0
                
        if back_btn.draw():
            game_state = "PLAYER_MENU"
            game_over = 0
    
    # Tela de loja
    elif game_state == "SHOP" and jogador:
        screen.blit(loja_img, (0, 0))
        draw_text("LOJA", title_font, gold, screen_width//2, 50, centered=True)
        draw_text(f"Seu Ouro: {jogador.getOuro()}", big_font, gold, screen_width//2, 100, centered=True)
        
        if potion_shop_btn.draw():
            if jogador.getOuro() >= 10:
                jogador.setOuro(jogador.getOuro() - 10)
                # Adicionar poção (implementar no banco se necessário)
                persistencia.banco.executar(
                    "UPDATE personagens SET ouro = ? WHERE id = ?",
                    (jogador.getOuro(), player_id)
                )
                potion_shop_btn.text = "Comprado!"
                pygame.display.update()
                pygame.time.delay(500)
                potion_shop_btn.text = "Poção de Vida (10 ouro)"
        
        if strength_potion_btn.draw():
            if jogador.getOuro() >= 15:
                jogador.setOuro(jogador.getOuro() - 15)
                jogador.setForca(jogador.getForca() + 2)
                jogador.setAtaque(jogador.getAtaque() + 2)
                persistencia.banco.executar(
                    "UPDATE personagens SET ouro = ?, forca = ?, ataque = ? WHERE id = ?",
                    (jogador.getOuro(), jogador.getForca(), jogador.getAtaque(), player_id)
                )
                strength_potion_btn.text = "Comprado!"
                pygame.display.update()
                pygame.time.delay(500)
                strength_potion_btn.text = "Poção de Força (15 ouro)"
        
        if armor_btn.draw():
            if jogador.getOuro() >= 25:
                jogador.setOuro(jogador.getOuro() - 25)
                jogador.setDefesa(jogador.getDefesa() + 5)
                persistencia.banco.executar(
                    "UPDATE personagens SET ouro = ?, defesa = ? WHERE id = ?",
                    (jogador.getOuro(), jogador.getDefesa(), player_id)
                )
                armor_btn.text = "Comprado!"
                pygame.display.update()
                pygame.time.delay(500)
                armor_btn.text = "Armadura Melhorada (25 ouro)"
        
        if back_btn.draw():
            game_state = "PLAYER_MENU"
    
    # Tela de atributos
    elif game_state == "ATTRIBUTES" and jogador:
        screen.fill(dark_blue)
        draw_text("MELHORAR ATRIBUTOS", title_font, gold, screen_width//2, 50, centered=True)
        draw_text(f"Pontos Disponíveis: {jogador.getPontosAtributo()}", big_font, blue, 
                 screen_width//2, 100, centered=True)
        
        # Atualizar textos dos botões
        strength_btn.text = f"Força: {jogador.getForca()} (Aumenta Ataque)"
        intelligence_btn.text = f"Inteligência: {jogador.getInteligencia()} (Aumenta Habilidades)"
        agility_btn.text = f"Agilidade: {jogador.getAgilidade()} (Aumenta Esquiva)"
        
        if strength_btn.draw() and jogador.getPontosAtributo() > 0:
            jogador.setPontosAtributo(jogador.getPontosAtributo() - 1)
            jogador.setForca(jogador.getForca() + 1)
            jogador.setAtaque(jogador.getAtaque() + 1)
            persistencia.banco.executar(
                "UPDATE personagens SET pontos_atributo = ?, forca = ?, ataque = ? WHERE id = ?",
                (jogador.getPontosAtributo(), jogador.getForca(), jogador.getAtaque(), player_id)
            )
        
        if intelligence_btn.draw() and jogador.getPontosAtributo() > 0:
            jogador.setPontosAtributo(jogador.getPontosAtributo() - 1)
            jogador.setInteligencia(jogador.getInteligencia() + 1)
            persistencia.banco.executar(
                "UPDATE personagens SET pontos_atributo = ?, inteligencia = ? WHERE id = ?",
                (jogador.getPontosAtributo(), jogador.getInteligencia(), player_id)
            )
        
        if agility_btn.draw() and jogador.getPontosAtributo() > 0:
            jogador.setPontosAtributo(jogador.getPontosAtributo() - 1)
            jogador.setAgilidade(jogador.getAgilidade() + 1)
            persistencia.banco.executar(
                "UPDATE personagens SET pontos_atributo = ?, agilidade = ? WHERE id = ?",
                (jogador.getPontosAtributo(), jogador.getAgilidade(), player_id)
            )
        
        if back_btn.draw():
            game_state = "PLAYER_MENU"
    
    # Eventos
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            clicked = True
        else:
            clicked = False

    pygame.display.update()

pygame.quit()