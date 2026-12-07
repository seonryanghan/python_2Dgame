import pygame

pygame.init()

player_path = ("assets/sprites/player.png")


def load_player():
    
    player_image = pygame.image.load(player_path).convert_alpha
    
    player_ract = pygame.Rect(100, 100, 32, 32) 