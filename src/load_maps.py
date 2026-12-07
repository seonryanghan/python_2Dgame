import pygame
import src.settings as cfg

pygame.init()


class LoadMap:

    def __init__(self, map_data, tilesets_path, tile_position):
        self.map_data = map_data
        self.tiles = {}
        self.tilesets = {}
        for name, path in tilesets_path.items():
            self.tilesets[name] = pygame.image.load(path).convert_alpha()

        self.load_tiles(tile_position)

    def load_tiles(self, tile_position):
        tile_size = 16

        for tile_code, (tileset_name, x, y) in tile_position.items():
            tileset = self.tilesets[tileset_name]
            tile = tileset.subsurface(
                pygame.Rect(x, y, tile_size, tile_size)
            ).copy()

            tile = pygame.transform.scale(
                tile,
                (cfg.TILE_SIZE, cfg.TILE_SIZE)
            )

            self.tiles[tile_code] = tile

    def get_tile_collsion(self, collsion_tiles):
        tile_collsion = []

        for row_index, row in enumerate(self.map_data):
            for col_index, tile_code in enumerate(row):
                if tile_code in (collsion_tiles(None, False))[1]:
                    x = col_index * 32
                    y = row_index * 32

                rect = (x, y, 32, 32)
                tile_collsion.append(rect)

        return tile_collsion

    def tiles_draw(self, screen):
        for row_index, row in enumerate(self.map_data):
            for col_index, tile_code in enumerate(row):

                if tile_code == 0:
                    continue

                tile_image = self.tiles[tile_code]

                x = col_index * 32
                y = row_index * 32

                screen.blit(tile_image, (x, y))
