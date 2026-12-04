import pygame

pygame.init()


class MapTile:

    def __init__(self, map_data, path,tile_position):
        self.mapdata = map_data
        self.tiles = {}
        self.path = pygame.image.load(path).convert_alpha()
        self.load_tiles(tile_position)

    def load_tiles(self, tile_position):
        tile_size = 16
        
        for tile_code, (x, y) in tile_position.item():
            