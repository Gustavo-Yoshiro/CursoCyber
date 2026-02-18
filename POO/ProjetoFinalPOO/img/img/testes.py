import pygame

pygame.init()

clock = pygame.time.Clock()
fps = 60
#telinha
painel = 150
tela_largura = 800
tela_altura = 400 + painel

tela = pygame.display.set_mode((tela_largura,tela_altura))
pygame.display.set_caption('RPG')


#imagem de fundo
imagem_fundo = pygame.image.load('Hills Free (update 3.0).png').convert_alpha()
imagem_fundo = pygame.transform.scale(imagem_fundo, (tela_largura, 400))

#painel
painel_imagem = pygame.image.load('Icones\panel.png').convert_alpha()


def aplica_fundo():
    tela.blit(imagem_fundo,(0,0))

def aplica_painel():
    tela.blit(painel_imagem,(0,tela_altura - painel))


rodando = True
while rodando:

    clock.tick(fps)

    aplica_fundo()
    aplica_painel()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            rodando = False

    pygame.display.update()

pygame.quit()
