from wss import *

game_map = Map(Difficulty.EASY, 10)

player = Player(
    maxStrength=20,
    maxWater=20,
    maxFood=20
)

game = Game(player, game_map)

game.print_map()