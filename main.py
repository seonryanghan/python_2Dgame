import pygame
import src.settings as cfg
import src.game_map.map1 as map1
from load_maps import LoadMap

pygame.init()
screen = pygame.display.set_mode((cfg.SCREEN_WIDTH, cfg.SCREEN_HEIGHT))
clock = pygame.time.Clock()
pygame.display.set_caption(cfg.TITLE)
running = True

load_map1 = LoadMap(
    map1.game_map,
    map1.tilesets_path,
    map1.tile_position
)

current_map = load_map1

while running:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(cfg.BACKROUND_COLOR)
    
    current_map.draw(screen)

    pygame.display.flip()

    clock.tick(cfg.FPS)

pygame.quit()
