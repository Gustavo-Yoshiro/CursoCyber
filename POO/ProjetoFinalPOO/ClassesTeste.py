import pygame
import sys

pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
fps = 60

# Função para cortar uma spritesheet em frames
def load_spritesheet(path, frame_width, frame_height, scale=3):
    try:
        sheet = pygame.image.load(path).convert_alpha()
    except pygame.error:
        print(f"Erro ao carregar imagem: {path}")
        return []

    sheet_width = sheet.get_width()
    sheet_height = sheet.get_height()
    
    num_frames = sheet_width // frame_width

    if frame_width * num_frames > sheet_width:
        num_frames -= 1

    frames = []
    for i in range(num_frames):
        rect = pygame.Rect(i * frame_width, 0, frame_width, frame_height)
        if rect.right <= sheet_width:
            frame = sheet.subsurface(rect)
            frame = pygame.transform.scale(frame, (frame_width * scale, frame_height * scale))
            frames.append(frame)
        else:
            print(f"Frame {i} fora da área da imagem, ignorado.")

    return frames

# Carrega animações
idle_frames = load_spritesheet("RpgTurnos/img/Knight/Knight_1/Idle.png", 128, 128)
attack_frames = load_spritesheet("RpgTurnos/img/Knight/Knight_1/Attack 1.png", 128, 128)
hurt_frames = load_spritesheet("RpgTurnos/img/Knight/Knight_1/Hurt.png", 128, 128)
death_frames = load_spritesheet("RpgTurnos/img/Knight/Knight_1/Dead.png", 128, 128)

animation_list = [idle_frames, attack_frames, hurt_frames, death_frames]

action = 0  # idle
frame_index = 0
update_time = pygame.time.get_ticks()
animation_cooldown = 100

# Modo de depuração para exibir todos os frames antes da execução do jogo
for idx, frame in enumerate(attack_frames):
    screen.fill((30, 30, 30))
    screen.blit(frame, (300, 200))
    pygame.display.flip()
    pygame.time.delay(500)

# Loop principal
running = True
while running:
    dt = clock.tick(fps)
    screen.fill((30, 30, 30))

    # Atualiza animação
    current_time = pygame.time.get_ticks()
    if current_time - update_time > animation_cooldown:
        update_time = current_time
        frame_index += 1
        if frame_index >= len(animation_list[action]):
            if action == 3:
                frame_index = len(animation_list[action]) - 1
            else:
                action = 0
                frame_index = 0

    # Desenha
    image = animation_list[action][frame_index]
    rect = image.get_rect(center=(400, 300))
    screen.blit(image, rect)

    # Eventos
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_a:
                action = 1
                frame_index = 0
                update_time = pygame.time.get_ticks()
            elif event.key == pygame.K_h:
                action = 2
                frame_index = 0
                update_time = pygame.time.get_ticks()
            elif event.key == pygame.K_d:
                action = 3
                frame_index = 0
                update_time = pygame.time.get_ticks()
            elif event.key == pygame.K_f:  # Exibe todos os frames da animação atual
                for frame in animation_list[action]:
                    screen.fill((30, 30, 30))
                    screen.blit(frame, (300, 200))
                    pygame.display.flip()
                    pygame.time.delay(500)

    pygame.display.flip()

pygame.quit()
sys.exit()