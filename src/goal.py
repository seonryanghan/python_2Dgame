import pygame


def get_goal_rects(map_data, tile_size, goal_code=4):
    return [
        pygame.Rect(col * tile_size, row * tile_size, tile_size, tile_size)
        for row, tiles in enumerate(map_data)
        for col, code in enumerate(tiles)
        if code == goal_code
    ]


def reached(player_rect, goal_rects):
    return player_rect.collidelist(goal_rects) != -1


def make_clear_overlay(size):
    overlay = pygame.Surface(size, pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 150))

    panel = pygame.Rect(0, 0, min(300, size[0] - 16), 126)
    panel.center = overlay.get_rect().center
    pygame.draw.rect(overlay, (24, 31, 43), panel, border_radius=12)
    pygame.draw.rect(overlay, (126, 224, 169),
                     panel, width=2, border_radius=12)

    font = pygame.font.Font(None, 58)
    text = font.render("CLEAR", True, (239, 250, 245))
    overlay.blit(text, text.get_rect(center=panel.center))
    return overlay
