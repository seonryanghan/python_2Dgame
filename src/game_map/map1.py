tilesets_path = {
    "ground": "assets/sprites/ground.png",
    "platform": "assets/sprites/platform.png"
}
tile_position = {
        1: ("ground", 0, 0),
        2: ("ground", 16, 0),
        3: ("platform", 0, 0)
    }

collision_tiles = {
    1: ("바닥", True),
    2: ("흙", True),
    3: ("플랫폼", True)
}


game_map = [[0] * 60 for _ in range(33)]

game_map[32] = [1] * 60

game_map[25][5] = 3
game_map[25][6] = 3
game_map[25][7] = 3

game_map[20][10] = 3
game_map[20][11] = 3
game_map[20][12] = 3

