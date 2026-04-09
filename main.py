import pygame #importamos el modulo que dara la interfaz grafica
from games import state #importamos las funciones que verifican el estado del juego
import hud_components # la creacion de texto y botones

width = 1000
height = 800

pygame.init()
state.load() #se encarga de cargar la partida
display = pygame.display.set_mode((width, height))
font = pygame.font.SysFont("times new roman", 35) #creamos la fuente para el texto de la pantalla
running = True


while running == True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT: #decimos que si el tipo de evento es igual al de pygame quit que es cerrar cambia el valor a falso y se corta el while
            state.save()
            running = False

    display.fill((100, 25, 24)) #nos da una pantalla color rojo actualizandolo
    hud_components.dibujar_interfaz(display,font, state.data["cash"])

    pygame.display.flip()

pygame.quit() #esta fuera del ciclo para cerrar por completo y no dejar procesos en segundo plano
