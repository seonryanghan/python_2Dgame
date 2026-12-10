
import pygame


def touches_enemy(player_rect: pygame.Rect, enemy_rects) -> bool:
    return any(player_rect.colliderect(enemy_rect)
               for enemy_rect in enemy_rects)


def resolve_motion(
    rect: pygame.Rect,
    dx: int,
    dy: int,
    solid_tiles,
) -> tuple[pygame.Rect, bool]:

    moved = rect.copy()

    if dx:
        moved.x += dx
        for tile in solid_tiles:
            if rect.bottom <= tile.top or rect.top >= tile.bottom:
                continue
            if dx > 0 and rect.right <= tile.left < moved.right:
                moved.right = tile.left
            elif dx < 0 and moved.left < tile.right <= rect.left:
                moved.left = tile.right

    if dy:
        moved.y += dy
        for tile in solid_tiles:
            if moved.right <= tile.left or moved.left >= tile.right:
                continue
            if dy > 0 and rect.bottom <= tile.top < moved.bottom:
                moved.bottom = tile.top
            elif dy < 0 and moved.top < tile.bottom <= rect.top:
                moved.top = tile.bottom

    grounded = dy >= 0 and any(
        moved.bottom == tile.top
        and moved.left < tile.right
        and moved.right > tile.left
        for tile in solid_tiles
    )
    return moved, grounded
