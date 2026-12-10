from functools import lru_cache
import src.settings as cfg

import pygame


ENEMY_SHEET = "assets/sprites/slime_green.png"
CELL = 24
SCALE = 2
SPEED = 60
ANIMATION_FPS = 8


@lru_cache(maxsize=8)
def _load_frames(ENEMY_SHEET):
    sheet = pygame.image.load(str(ENEMY_SHEET)).convert_alpha()
    row = 1
    frame_count = 4
    y = row * CELL
    draw_size = (CELL * SCALE, CELL * SCALE)

    right_frames = tuple(
        pygame.transform.scale(
            sheet.subsurface((col * CELL, y, CELL, CELL)),
            draw_size,
        )
        for col in range(frame_count)
    )
    left_frames = tuple(
        pygame.transform.flip(frame, True, False)
        for frame in right_frames
    )

    return {1: right_frames, -1: left_frames}


class Enemy:
    def __init__(self, spawn_feet, sheet_path=ENEMY_SHEET):
        self.spawn_feet = tuple(spawn_feet)
        self.rect = pygame.Rect(0, 0, 28, 30)
        self._frames = _load_frames(sheet_path)
        self.reset()

    def reset(self):
        self.rect.midbottom = self.spawn_feet
        self._direction = 1
        self._walk_remainder = 0.0
        self._animation_time = 0.0

    def update(self, solid_tiles):
        frame_time = 1 / cfg.FPS
        self._animation_time += frame_time
        self._walk_remainder += SPEED * frame_time
        pixels = int(self._walk_remainder)
        self._walk_remainder -= pixels

        for _ in range(pixels):
            next_rect = self.rect.move(self._direction, 0)
            front_x = (
                next_rect.right - 1 if self._direction > 0 else next_rect.left
            )
            floor_ahead = any(
                tile.top == next_rect.bottom and
                tile.left <= front_x < tile.right
                for tile in solid_tiles
            )

            if not floor_ahead or next_rect.collidelist(solid_tiles) != -1:
                self._direction *= -1
                self._walk_remainder = 0.0
                break

            self.rect.x = next_rect.x

    def draw(self, screen):
        frames = self._frames[self._direction]
        frame = frames[int(self._animation_time * ANIMATION_FPS) % len(frames)]
        screen.blit(frame, frame.get_rect(midbottom=self.rect.midbottom))
