import pygame
import random
import button  # Certifique-se de ter o módulo 'button.py' com a classe Button definida
from RpgTurnos.Persistencia.Impl.BancoDeDados import BancoDeDados
from RpgTurnos.Persistencia.Impl.RpgPersistenciaImpl import RpgPersistenciaImpl
from RpgTurnos.Service.Impl.RpgServiceImpl import RpgServiceImpl

pygame.init()
clock = pygame.time.Clock()
fps = 60

# ===============================
# CONFIGURAÇÃO DA JANELA
# ===============================
bottom_panel = 150
screen_width = 800
screen_height = 400 + bottom_panel
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("RPG Battle")

# ===============================
# VARIÁVEIS GLOBAIS DE ESTADO
# ===============================
game_state = "MENU"  # Pode ser "MENU" ou "BATALHA"

# ===============================
# INTEGRAÇÃO COM PERSISTÊNCIA E SERVICE
# ===============================
db = BancoDeDados()
db.criarBanco()
persistencia = RpgPersistenciaImpl()
rpg_service = RpgServiceImpl(persistencia)

# Usaremos um ID fixo para este exemplo
player_id = 1
# Crie o personagem se ainda não estiver cadastrado
rpg_service.criar_personagem("Knight", 1)

# ===============================
# VARIÁVEIS GLOBAIS DE PROGRESSO (MENU)
# ===============================
player_phase = 1
player_level = 1
player_xp = 0
def xp_to_level(level):
    return level * 10

# ===============================
# FONTES, CORES E IMAGENS
# ===============================
font = pygame.font.SysFont('Times New Roman', 26)
big_font = pygame.font.SysFont('Times New Roman', 48)
red   = (255, 0, 0)
green = (0, 255, 0)
black = (0, 0, 0)
white = (255, 255, 255)

# Carregar imagens (ajuste os caminhos conforme seu projeto)
background_img = pygame.image.load('RpgTurnos/img/Background/background.png').convert_alpha()
panel_img = pygame.image.load('RpgTurnos/img/Icons/panel.png').convert_alpha()
potion_img = pygame.image.load('RpgTurnos/img/Icons/potion.png').convert_alpha()
restart_img = pygame.image.load('RpgTurnos/img/Icons/restart.png').convert_alpha()
victory_img = pygame.image.load('RpgTurnos/img/Icons/victory.png').convert_alpha()
defeat_img = pygame.image.load('RpgTurnos/img/Icons/defeat.png').convert_alpha()
sword_img = pygame.image.load('RpgTurnos/img/Icons/sword.png').convert_alpha()
menu_bg_img = background_img

# ===============================
# FUNÇÕES AUXILIARES
# ===============================
def draw_text(text, font, text_col, x, y):
    img = font.render(text, True, text_col)
    screen.blit(img, (x, y))

def draw_bg():
    screen.blit(background_img, (0, 0))
    
def draw_panel():
    screen.blit(panel_img, (0, screen_height - bottom_panel))
    
def draw_menu():
    # Menu simples: exibe o background, título e instrução
    screen.blit(menu_bg_img, (0, 0))
    draw_text("RPG Battle", big_font, black, 300, 100)
    draw_text("Clique no botão para iniciar a batalha", font, black, 250, 200)
    # Botões extras para salvar progresso e adicionar atributos são mostrados no menu

# ===============================
# CLASSES DO JOGO
# ===============================
class Fighter():
    def __init__(self, x, y, name, max_hp, strength, potions):
        self.name = name
        self.max_hp = max_hp
        self.hp = max_hp
        self.strength = strength
        self.start_potions = potions
        self.potions = potions
        self.alive = True
        self.animation_list = []
        self.frame_index = 0
        self.action = 0   # 0: idle, 1: attack, 2: hurt, 3: death
        self.update_time = pygame.time.get_ticks()
        # Carregar imagens de animação (idle, attack, hurt, death)
        temp_list = []
        for i in range(8):
            img = pygame.image.load(f'RpgTurnos/img/{self.name}/Idle/{i}.png')
            img = pygame.transform.scale(img, (img.get_width()*3, img.get_height()*3))
            temp_list.append(img)
        self.animation_list.append(temp_list)
        temp_list = []
        for i in range(8):
            img = pygame.image.load(f'RpgTurnos/img/{self.name}/Attack/{i}.png')
            img = pygame.transform.scale(img, (img.get_width()*3, img.get_height()*3))
            temp_list.append(img)
        self.animation_list.append(temp_list)
        temp_list = []
        for i in range(3):
            img = pygame.image.load(f'RpgTurnos/img/{self.name}/Hurt/{i}.png')
            img = pygame.transform.scale(img, (img.get_width()*3, img.get_height()*3))
            temp_list.append(img)
        self.animation_list.append(temp_list)
        temp_list = []
        for i in range(10):
            img = pygame.image.load(f'RpgTurnos/img/{self.name}/Death/{i}.png')
            img = pygame.transform.scale(img, (img.get_width()*3, img.get_height()*3))
            temp_list.append(img)
        self.animation_list.append(temp_list)
        self.image = self.animation_list[self.action][self.frame_index]
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.id = None  # Para sincronização com o banco (ex: ID do inimigo)
        
    def update(self):
        animation_cooldown = 100
        self.image = self.animation_list[self.action][self.frame_index]
        if pygame.time.get_ticks() - self.update_time > animation_cooldown:
            self.update_time = pygame.time.get_ticks()
            self.frame_index += 1
        if self.frame_index >= len(self.animation_list[self.action]):
            if self.action == 3:
                self.frame_index = len(self.animation_list[self.action]) - 1
            else:
                self.idle()
                
    def idle(self):
        self.action = 0
        self.frame_index = 0
        self.update_time = pygame.time.get_ticks()
        
    def attack(self, target):
        rand = random.randint(-5, 5)
        damage = self.strength + rand
        target.hp -= damage
        target.hurt()
        if target.hp < 1:
            target.hp = 0
            target.alive = False
            target.death()
        dt = DamageText(target.rect.centerx, target.rect.y, str(damage), red)
        damage_text_group.add(dt)
        self.action = 1
        self.frame_index = 0
        self.update_time = pygame.time.get_ticks()
        
    def hurt(self):
        self.action = 2
        self.frame_index = 0
        self.update_time = pygame.time.get_ticks()
        
    def death(self):
        self.action = 3
        self.frame_index = 0
        self.update_time = pygame.time.get_ticks()
        
    def reset(self):
        self.alive = True
        self.potions = self.start_potions
        self.hp = self.max_hp
        self.frame_index = 0
        self.action = 0
        self.update_time = pygame.time.get_ticks()
        
    def draw(self):
        screen.blit(self.image, self.rect)
        
class HealthBar():
    def __init__(self, x, y, hp, max_hp):
        self.x = x
        self.y = y
        self.hp = hp
        self.max_hp = max_hp
        
    def draw(self, hp):
        self.hp = hp
        ratio = self.hp / self.max_hp
        pygame.draw.rect(screen, red, (self.x, self.y, 150, 20))
        pygame.draw.rect(screen, green, (self.x, self.y, 150 * ratio, 20))
        
class DamageText(pygame.sprite.Sprite):
    def __init__(self, x, y, damage, colour):
        pygame.sprite.Sprite.__init__(self)
        self.image = font.render(damage, True, colour)
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.counter = 0
        
    def update(self):
        self.rect.y -= 1
        self.counter += 1
        if self.counter > 30:
            self.kill()

damage_text_group = pygame.sprite.Group()

# ===============================
# FUNÇÃO: INICIAR BATALHA
# ===============================
def iniciar_batalha():
    global knight, bandit_list, knight_health_bar, bandit1_health_bar, bandit2_health_bar
    global action_cooldown, current_fighter, game_over, clicked
    action_cooldown = 0
    current_fighter = 1
    game_over = 0
    clicked = False
    # Chama o método do service para iniciar a partida
    rpg_service.iniciar_partida(player_id)
    knight = Fighter(200, 260, 'Knight', 100, 10, 3)
    # Cria dois inimigos via service – suas informações podem ser obtidas e salvas no banco
    rpg_service.criar_inimigo("Bandit", "Melee", 1, 1)
    rpg_service.criar_inimigo("Bandit", "Melee", 1, 1)
    bandit1 = Fighter(550, 270, 'Bandit', 20, 6, 1)
    bandit2 = Fighter(700, 270, 'Bandit', 20, 6, 1)
    # Atribuir IDs fictícios para sincronizar com o banco
    bandit1.id = 1
    bandit2.id = 2
    bandit_list = [bandit1, bandit2]
    knight_health_bar = HealthBar(100, screen_height - bottom_panel + 40, knight.hp, knight.max_hp)
    bandit1_health_bar = HealthBar(550, screen_height - bottom_panel + 40, bandit1.hp, bandit1.max_hp)
    bandit2_health_bar = HealthBar(550, screen_height - bottom_panel + 100, bandit2.hp, bandit2.max_hp)
    damage_text_group.empty()

# ===============================
# BOTÕES (usando a classe Button do módulo button)
# ===============================
potion_button = button.Button(screen, 100, screen_height - bottom_panel + 70, potion_img, 64, 64)
restart_button = button.Button(screen, 330, 120, restart_img, 120, 30)
start_battle_button = button.Button(screen, 300, 350, restart_img, 200, 80)
save_progress_button = button.Button(screen, 50, 300, restart_img, 150, 50)
add_attribute_button = button.Button(screen, 250, 300, restart_img, 150, 50)

# ===============================
# VARIÁVEIS DE CONTROLE DE BATALHA
# ===============================
action_cooldown = 0
action_wait_time = 90
current_fighter = 1
game_over = 0
clicked = False
pygame.mouse.set_visible(True)

# ===============================
# LOOP PRINCIPAL
# ===============================
running = True
while running:
    clock.tick(fps)
    
    if game_state == "MENU":
        draw_menu()
        # Botão para iniciar batalha
        if start_battle_button.draw():
            iniciar_batalha()
            game_state = "BATALHA"
            pygame.mouse.set_visible(True)
        # Botões extras no menu: salvar progresso e adicionar atributo
        if save_progress_button.draw():
            rpg_service.salvar_progresso(player_id)
            draw_text("Progresso Salvo!", font, black, 50, 260)
        if add_attribute_button.draw():
            rpg_service.adicionar_atributo(player_id, "forca", 1)
            draw_text("Força +1!", font, black, 250, 260)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
    elif game_state == "BATALHA":
        draw_bg()
        draw_panel()
        knight_health_bar.draw(knight.hp)
        bandit1_health_bar.draw(bandit_list[0].hp)
        bandit2_health_bar.draw(bandit_list[1].hp)
        knight.update()
        knight.draw()
        for b in bandit_list:
            b.update()
            b.draw()
        damage_text_group.update()
        damage_text_group.draw(screen)
        
        # Controle de ações do jogador
        attack = False
        potion = False
        target = None
        pygame.mouse.set_visible(True)
        pos = pygame.mouse.get_pos()
        for b in bandit_list:
            if b.rect.collidepoint(pos):
                pygame.mouse.set_visible(False)
                screen.blit(sword_img, pos)
                if clicked and b.alive:
                    attack = True
                    target = b
        if potion_button.draw():
            potion = True
        draw_text(str(knight.potions), font, red, 150, screen_height - bottom_panel + 70)
        
        if game_over == 0:
            # Turno do jogador
            if knight.alive:
                if current_fighter == 1:
                    action_cooldown += 1
                    if action_cooldown >= action_wait_time:
                        if attack and target is not None:
                            knight.attack(target)
                            if not target.alive:
                                rpg_service.derrotar_inimigo(player_id, target.id)
                            current_fighter += 1
                            action_cooldown = 0
                        elif potion:
                            if knight.potions > 0:
                                heal = 15
                                if knight.max_hp - knight.hp < heal:
                                    heal = knight.max_hp - knight.hp
                                knight.hp += heal
                                knight.potions -= 1
                                dt = DamageText(knight.rect.centerx, knight.rect.y, str(heal), green)
                                damage_text_group.add(dt)
                                current_fighter += 1
                                action_cooldown = 0
            else:
                game_over = -1
                
            # Turno dos inimigos
            for idx, b in enumerate(bandit_list):
                if current_fighter == 2 + idx:
                    if b.alive:
                        action_cooldown += 1
                        if action_cooldown >= action_wait_time:
                            b.attack(knight)
                            current_fighter += 1
                            action_cooldown = 0
                    else:
                        current_fighter += 1
                        
            if current_fighter > 3:
                current_fighter = 1
                
            if sum(1 for b in bandit_list if b.alive) == 0:
                game_over = 1
                
            if game_over != 0:
                if game_over == 1:
                    screen.blit(victory_img, (250, 50))
                    # Atualiza XP e fase (exemplo simples)
                    player_xp += 20
                    if player_xp >= xp_to_level(player_level):
                        player_level += 1
                        player_xp = 0
                    player_phase += 1
                elif game_over == -1:
                    screen.blit(defeat_img, (290, 50))
                if restart_button.draw():
                    knight.reset()
                    for b in bandit_list:
                        b.reset()
                    current_fighter = 1
                    action_cooldown = 0
                    game_over = 0
                    game_state = "MENU"
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                clicked = True
            else:
                clicked = False

    pygame.display.update()

pygame.quit()