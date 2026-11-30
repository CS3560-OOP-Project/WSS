from wss.map import Map
from wss.game import Difficulty
from wss.player import Player
from wss.vision import *

game_map = Map(Difficulty.EASY, 10, 10)
player = Player(10, 10, 10)
game_map.place_player(player, 0, 5)

vision = FarSightVision(player, game_map)


game_map.print_map()
print("Food: ", vision.closestFood())
print("Trader: ", vision.closestTrader())
print("Water: ", vision.closestWater())