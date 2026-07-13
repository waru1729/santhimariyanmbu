import pygame
import random
pygame.init()
screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Add Custom Event")
clock = pygame.time.Clock()
sprite1 = pygame.Rect(100, 150, 50, 50)
sprite2 = pygame.Rect(300, 150, 50, 50)
color1 = (255, 0, 0)  # Red
color2 = (0, 0, 255)  # Blue
CHANGE_COLOR = pygame.USEREVENT + 1
pygame.time.set_timer(CHANGE_COLOR, 2000) 
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == CHANGE_COLOR:
            color1 = (random.randint(0,255), random.randint(0,255), random.randint(0,255))
            color2 = (random.randint(0,255), random.randint(0,255), random.randint(0,255))
            
            
    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, color1, sprite1)
    pygame.draw.rect(screen, color2, sprite2)
    
    pygame.display.flip()
    clock.tick(60)

pygame.quit()