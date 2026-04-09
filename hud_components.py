import pygame

def dibujar_interfaz (display, font, cash):
    text = font.render(f"cash: $ {cash}", True, (255, 255 , 255))
    display.blit(text, (20,20))

def dibujar_boton(display, rect, text, font, bloqueado = False): 
    color = (100, 100 ,100) if bloqueado else (0, 200, 0)
    pygame.draw.rect(display, color, rect)