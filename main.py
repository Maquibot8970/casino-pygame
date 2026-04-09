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

#los botones que aparecen para desbloquear un juego y los parentesis siguen la estructura (x, y, width, height)
button_aviador = pygame.Rect(100, 200, 200, 100)
button_blackjack = pygame.Rect(400, 200, 200, 100)
button_poker = pygame.Rect(700, 200, 200, 100)

while running == True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT: #decimos que si el tipo de evento es igual al de pygame quit que es cerrar cambia el valor a falso y se corta el while
            state.save()
            running = False
        
        if event.type == pygame.MOUSEBUTTONDOWN: #clic en el boton
            if event.button == 1:
                if button_blackjack.collidepoint(event.pos):
                    if state.data["blocked_games"]["blackjack"]:
                        print("Bloqueado, no tienes dinero suficiente")
                    else:
                        print ("Entrando a blackjack")


    display.fill((100, 25, 24)) #nos da una pantalla color rojo actualizandolo

    color_blackjack = (50, 50, 50) if state.data["blocked_games"]["blackjack"] else (0, 200, 0)

    pygame.draw.rect(display, (0, 200, 0), button_aviador)
    pygame.draw.rect(display, (50, 50, 50), button_poker)


    hud_components.dibujar_interfaz(display,font, state.data["cash"])

    pygame.display.flip()

pygame.quit() #esta fuera del ciclo para cerrar por completo y no dejar procesos en segundo plano
