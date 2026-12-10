tilesets_path = {
    "ground": "assets/sprites/ground.png",
    "platform": "assets/sprites/platform.png"
}
tile_position = {
        1: ("ground", 0, 0),
        2: ("ground", 16, 0),
        3: ("platform", 0, 0),
        4: ("ground", 128, 48)
    }

collision_tiles = {
    1: ("바닥", True),
    2: ("흙", True),
    3: ("플랫폼", True),
    4: ("도착지점", False)
}

game_map = [[0] * 45 for _ in range(24)]

game_map[23][0:8] = [1] * 8

game_map[22][13:21] = [1] * 8
game_map[23][13:21] = [2] * 8

game_map[20][24:29] = [1] * 5
game_map[21][24:29] = [2] * 5
game_map[22][24:29] = [2] * 5
game_map[23][24:29] = [2] * 5

game_map[17][31:34] = [1] * 3
game_map[18][32:35] = [2] * 3
game_map[19][32:35] = [2] * 3
game_map[20][32:35] = [2] * 3
game_map[21][32:35] = [2] * 3
game_map[22][32:35] = [2] * 3
game_map[23][32:35] = [2] * 3

game_map[20][0:3] = [3] * 3
game_map[17][4:7] = [3] * 4
game_map[19][10:13] = [3] * 3
game_map[7][40:45] = [3] * 5
game_map[14][27:31] = [3] * 4
game_map[12][6:26] = [3] * 20
game_map[9][13:17] = [3] * 4
game_map[6][16:26] = [3] * 10
game_map[6][29:31] = [3] * 2
game_map[6][33:34] = [3] * 1
game_map[6][37:38] = [3] * 1

game_map[6][43:44] = [4] * 1
