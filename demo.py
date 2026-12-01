from wss import *
from wss.brain import Brain, CautiousBrain, AggressiveBrain, ResourceSeekingBrain
from wss.vision import Vision, FocusedVision, CautiousVision, KeenEyedVision, FarSightVision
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
            "1. Balanced Player (food=12, water=12, strength=12)\n"
            "2. Scout Player (food=9, water=9, strength=16)\n"
            "3. Tough Player (food=16, water=16, strength=8)\n"
            "Selection: "
        ).strip()

        if user_input_player in player_selection:
            player_class = player_selection[user_input_player]
            player = player_class()
            break

        input("Invalid selection, try again.\nPress Enter to continue...")

    print(f"Selected player: {player.__class__.__name__}\n")

    # brain selection
    brain_selection = {
        "1": Brain,
        "2": CautiousBrain,
        "3": AggressiveBrain,
        "4": ResourceSeekingBrain,
    }
    while True:
        user_input_brain = input(
            "Select a brain strategy:\n"
            "1. Base Brain\n"
            "2. Cautious Brain\n"
            "3. Aggressive Brain\n"
            "4. Resource-Seeking Brain\n"
            "Selection: "
        ).strip()

        if user_input_brain in brain_selection:
            player.brain = brain_selection[user_input_brain]()
            break

        input("Invalid selection, try again.\nPress Enter to continue...")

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
    player.vision = KeenEyedVision(player, game_map)
    game = Game(player, game_map)

    turn = 0
    while player.x < map_width - 1 and player.water > 0 and player.food > 0:
        clear_screen()
        banner()
        print(f"Turn {turn} | {player.__class__.__name__} | {player.brain.__class__.__name__} | {player.vision.__class__.__name__}")
        game.print_map()
        game.print_legend()
        game.print_player_data()

        if game.player_is_on_trader_cell():
            while True:
                cmd = input("You have wondered upon a trader!\nWould you like to start a trade? (y/n): ").lower().strip()
                if cmd == "y":
                    # Begin Trade
                    print("Handle Trade.")
                    break
                elif cmd == "n":
                    # Continue game
                    break
                else:
                    input("Invalid input, press enter to continue...")
            

        cmd = input("\nPress Enter for next turn (or 'q' to quit): ").strip().lower()
        if cmd == "q":
            break

        action = player.brain.makeMove(player, game_map=game_map)
        print(f"Last action: {action}")
        turn += 1

    clear_screen()
    banner()
    game.print_map()
    game.print_player_data()
    if player.x >= map_width - 1:
        print(f"\nVictory! Reached the East edge in {turn} turns!")
    elif player.water <= 0 or player.food <= 0:
        print(f"\nGame Over on turn {turn}: Player ran out of food or water.")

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