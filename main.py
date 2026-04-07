import pygame #importamos el modulo que dara la interfaz grafica

width = 1000
height = 800

pygame.init()
display = pygame.display.set_mode((width, height))
running = True

while running == True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

