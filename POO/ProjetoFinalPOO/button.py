# button.py
import pygame

class Button:
    def __init__(self, surface, x, y, image=None, size_x=None, size_y=None, 
                 text=None, font=None, text_color=(255, 255, 255), 
                 bg_color=(100, 100, 100), hover_color=(150, 150, 150)):
        self.surface = surface
        self.x = x
        self.y = y
        self.text = text
        self.font = font or pygame.font.SysFont(None, 30)
        self.text_color = text_color
        self.bg_color = bg_color
        self.hover_color = hover_color
        self.clicked = False
        
        if image:
            if size_x and size_y:
                self.image = pygame.transform.scale(image, (size_x, size_y))
            else:
                self.image = image
            self.rect = self.image.get_rect(topleft=(x, y))
            self.width = self.rect.width
            self.height = self.rect.height
        else:
            self.image = None
            # Criar superfície para o botão de texto
            self.width = 200
            self.height = 50
            self.rect = pygame.Rect(x, y, self.width, self.height)
    
    def draw(self):
        action = False
        pos = pygame.mouse.get_pos()
        
        # Verificar se o mouse está sobre o botão
        hover = self.rect.collidepoint(pos)
        
        # Desenhar botão
        if self.image:
            self.surface.blit(self.image, (self.x, self.y))
        else:
            # Desenhar fundo do botão
            color = self.hover_color if hover else self.bg_color
            pygame.draw.rect(self.surface, color, self.rect, border_radius=5)
            pygame.draw.rect(self.surface, (200, 200, 200), self.rect, 2, border_radius=5)
            
            # Desenhar texto
            if self.text:
                text_surf = self.font.render(self.text, True, self.text_color)
                text_rect = text_surf.get_rect(center=self.rect.center)
                self.surface.blit(text_surf, text_rect)
        
        # Verificar clique
        if hover:
            if pygame.mouse.get_pressed()[0] and not self.clicked:
                action = True
                self.clicked = True
        
        if not pygame.mouse.get_pressed()[0]:
            self.clicked = False
        
        return action