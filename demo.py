from wss import *


def banner() -> None:
    banner = r"""

 _     _  _______  _______ 
| | _ | ||       ||       |
| || || ||  _____||  _____|
|       || |_____ | |_____ 
|       ||_____  ||_____  |
|   _   | _____| | _____| |
|__| |__||_______||_______|
"""

    print(banner)

def welcome() -> None:
    print("+------------------------------------------+")
    print("|        Welcome to WSS, adventurer!       |")
    print("|   Prepare yourself for the world ahead.  |")
    print("+------------------------------------------+")



banner()
welcome()




game_map = Map(Difficulty.EASY, 10, 5)

player = Player(
    maxStrength=20,
    maxWater=20,
    maxFood=20
)

game = Game(player, game_map)

game.print_map()
game.print_player_data()