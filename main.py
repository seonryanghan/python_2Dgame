from functools import partial

import pygame

import src.settings as cfg

import src.game_map.map1 as map1
from src.load_maps import LoadMap
from src import goal
from src import game_over

from src import player
from src.enemy import Enemy
from src.collision import resolve_motion, touches_enemy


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

enemies = [
    Enemy((18 * 32 + 32 // 2, 22 * 32)),
    Enemy((20 * 32 + 32 // 2, 12 * 32)),
    Enemy((15 * 32 + 32 // 2, 12 * 32)),
    Enemy((10 * 32 + 32 // 2, 12 * 32)),
    Enemy((20 * 32 + 32 // 2, 6 * 32))
]

solid_tiles = current_map.get_tile_collsion(map1.collision_tiles)
move_player = partial(resolve_motion, solid_tiles=solid_tiles)

spawn_feet = (2 * cfg.TILE_SIZE, 23 * cfg.TILE_SIZE)
player.init(spawn_feet)

goal_rects = goal.get_goal_rects(map1.game_map, cfg.TILE_SIZE)
clear_overlay = goal.make_clear_overlay(screen.get_size())
game_over_overlay, retry_button = game_over.make_overlay(screen.get_size())

state = "playing"
running = True

while running:
    dt = clock.tick(cfg.FPS) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif state == "game_over":
            if game_over.retry_requested(event, retry_button):
                player.reset(spawn_feet)
                for enemy in enemies:
                    enemy.reset()
                state = "playing"
        elif state == "playing":
            player.handle_event(event)

    if not running:
        break

    if state == "playing":
        player.update(move_player)
        for enemy in enemies:
            enemy.update(solid_tiles)

        hit_enemy = touches_enemy(player.rect, (enemy.rect for enemy in enemies))
        fell = game_over.fell_below_screen(player.rect, screen.get_height())
        reached_goal = goal.reached(player.rect, goal_rects)

        if hit_enemy or fell:
            state = "game_over"
        elif reached_goal:
            state = "clear"

    screen.fill(cfg.BACKROUND_COLOR)
    current_map.tiles_draw(screen)
    for enemy in enemies:
        enemy.draw(screen)
    player.draw(screen)

    if state == "clear":
        screen.blit(clear_overlay, (0, 0))
    elif state == "game_over":
        screen.blit(game_over_overlay, (0, 0))

    pygame.display.flip()

pygame.quit()
