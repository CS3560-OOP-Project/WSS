from enum import Enum
from colorama import Fore, Style, init, Back

class Difficulty(Enum):
    """Represents the difficulty level and its game bonuses."""

    # NAME, Resource Bonus Chance, TRADER CHANCE, Bundle Ratio, Terrain Weight Modifier
    # Bundle ratio is used to calculate how much items are in a given bundle based on max stats (food,water)
    EASY =      ("EASY", 0.20, 0.05, 0.60, -1.5)
    MEDIUM =    ("MEDIUM", 0.12, 0.03, 0.40, -0.75)
    HARD =      ("HARD", 0.07, 0.02, 0.25, -0.1)

    def __init__(
        self,
        number: int,
        resource_spawn_chance: float,
        trader_chance: float,
        bundle_ratio: float,
        terrain_weight_modifier: float
    ):
        """Initialize a difficulty level."""
        self.number = number
        self.resource_spawn_chance = resource_spawn_chance
        self.trader_chance = trader_chance
        self.bundle_ratio = bundle_ratio
        self.terrain_weight_modifier = terrain_weight_modifier

    def __str__(self):
        # Returns the difficulty name
        return str(self.value[0])

    


class Game:
    def __init__(self, player, game_map):
        self.status = "Startup"
        self.player = player
        self.game_map = game_map

        # Start the player on the west and middle
        self.game_map.place_player(
            self.player,
            x=0,
            y=self.game_map.size_y // 2
        )

    def move_player(self, direction):
        current_x, current_y = self.player.position()

        new_x = current_x + direction.dx
        new_y = current_y + direction.dy

        if not self.game_map.in_bounds(new_x, new_y):
            return "You cannot leave the map."

        destination = self.game_map.get_cell(new_x, new_y)

        if not self.player.can_enter(destination.terrain):
            return "The player cannot afford this terrain."

        self.player.enter_terrain(destination.terrain)
        self.player.set_position(new_x, new_y)

        messages = self.player.collect_items(destination.items)

        return messages
    
    def player_is_on_trader_cell(self) -> bool:
        x, y = self.player.position()
        current_cell = self.game_map.get_cell(x, y)

        return current_cell.has_trader()

    def print_map(self):
        self.game_map.print_map()
    def print_legend(self):
        self.game_map.print_legend()
        
    def print_player_data(self):
        x, y = self.player.position()
        current_cell = self.game_map.get_cell(x, y)
        biome = current_cell.terrain.display_name

        print()
        print(Fore.CYAN + Style.BRIGHT + "PLAYER STATUS" + Style.RESET_ALL)
        print("+-----------------------------+")
        print(f"| Biome:    {biome:<17} |")
        print(f"| Position: ({x}, {y}){' ':<12}|")
        print(f"| Food:     {self.player.food}/{self.player.maxFood:<14} |")
        print(f"| Water:    {self.player.water}/{self.player.maxWater:<14} |")
        print(f"| Strength: {self.player.strength}/{self.player.maxStrength:<14} |")
        print(f"| Gold:     {self.player.gold:<17} |")
        print("+-----------------------------+")
    