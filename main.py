import pygame #importamos el modulo que dara la interfaz grafica

width = 1000
height = 800

pygame.init()
display = pygame.display.set_mode((width, height))
font = pygame.font.SysFont("times new roman", 35) #creamos la fuente para el texto de la pantalla
running = True


while running == True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT: #decimos que si el tipo de evento es igual al de pygame quit que es cerrar cambia el valor a falso y se corta el while
            running = False

    display.fill((100, 25, 24)) #nos da una pantalla color rojo actualizandolo
    texto_saldo = font.render("Dinero 50", True, (255, 255 , 255))
    display.blit(texto_saldo, (50, 50))

    pygame.display.flip()

pygame.quit() #esta fuera del ciclo para cerrar por completo y no dejar procesos en segundo plano
