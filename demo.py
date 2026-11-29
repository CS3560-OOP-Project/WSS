from wss import *
import os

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
    print()

def clear_screen() -> None:
    os.system("cls" if os.name == "nt" else "clear")

def main():
    banner()
    welcome()

    difficulty_selection = {
        "easy": Difficulty.EASY,
        "medium": Difficulty.MEDIUM,
        "hard": Difficulty.HARD
    }

    # Difficulty Selection
    while True:
        user_input_difficulty = input(
            "Select a difficulty (easy, medium, hard): "
        ).lower().strip()

        if user_input_difficulty in difficulty_selection:
            difficulty = difficulty_selection[user_input_difficulty]
            break

        input("Invalid selection, try again.\nPress Enter to continue...")

    print(f"Selected difficulty [{difficulty}]\n")

    # Player Selection
    player_selection = {
        "1": BalancedPlayer,
        "2": ScoutPlayer,
        "3": ToughPlayer
    }
    while True:
        user_input_player = input(
            "Select a player:\n"
            "1. Balanced Player\n"
            "2. Scout Player\n"
            "3. Tough Player\n"
            "Selection: "
        ).strip()

        if user_input_player in player_selection:
            player_class = player_selection[user_input_player]
            player = player_class()
            break

        input("Invalid selection, try again.\nPress Enter to continue...")

    print(f"Selected player: {player.__class__.__name__}\n")

    # Map Size
    while True:
        try:
            map_width = int(input("Enter map width: ").strip())
            map_height = int(input("Enter map height: ").strip())

            if map_width > 0 and map_height > 0:
                break

            print("Width and height must be greater than 0.")

        except ValueError:
            print("Please enter whole numbers.")

    print(f"Selected map size: {map_width} x {map_height}")

    clear_screen()
    banner()
    welcome() 

    # GAME START
    game_map = Map(difficulty, map_width, map_height)
    game = Game(player, game_map)
    game.print_map()
    game.print_legend()
    game.print_player_data()


main()

# game_map = Map(Difficulty.EASY, 10, 5)

# player = Player(
#     maxStrength=20,
#     maxWater=20,
#     maxFood=20
# )

# game = Game(player, game_map)

# game.print_map()
# game.print_player_data()