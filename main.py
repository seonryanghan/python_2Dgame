import pygame
import src.settings as cfg

pygame.init()
screen = pygame.display.set_mode((cfg.SCREEN_WIDTH, cfg.SCREEN_HEIGHT))
clock = pygame.time.Clock()
pygame.display.set_caption(cfg.TITLE)
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(cfg.BACKROUND_COLOR)

    pygame.display.flip()

    clock.tick(cfg.FPS)

pygame.quit()
