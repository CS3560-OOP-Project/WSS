from .cell import Cell
from .game import Difficulty
from .terrain import Terrain
from .player import Player

from colorama import Fore, Style, init

init(autoreset=True)

BIOME_COLORS = {
    "FOREST": Fore.GREEN,
    "DESERT": Fore.YELLOW,
    "MOUNTAIN": Fore.WHITE,
    "PLAINS": Fore.LIGHTGREEN_EX,
    "WATER": Fore.BLUE,
    "SWAMP": Fore.LIGHTBLACK_EX,
}


class Map:
    def __init__(self, difficulty: Difficulty, size_x:int, size_y:int ):
        
        # Initialize the map
        self.map: list(list(Cell)) = [] 
        self.size_x = size_x
        self.size_y = size_y
        
        for y in range(size_y):
            row = []
            for x in range(size_x):
                #TODO Custom Terrain randomness
                row.append(
                    Cell(Terrain.FOREST, Difficulty.EASY, 10, 10)
                )

            self.map.append(row)

    def in_bounds(self, x, y):
        return (
            0 <= x < self.size_x
            and 0 <= y < self.size_y
        )
    
    def get_cell(self, x, y) -> Cell:
        return self.map[y][x]

    def place_player(self, player:Player, x:int, y:int):
        if not self.in_bounds(x, y):
            raise ValueError("Player position is outside the map.")
    
        player.set_position(x, y)
        self.get_cell(x, y).player_on_cell = True

    def print_map(self):
        for y in range(len(self.map)):
            for x in range(len(self.map[0])):
                cell = self.map[y][x]

                # If Terrain is an Enum, use .name
                biome_name = cell.terrain.name
                color = BIOME_COLORS.get(biome_name, Fore.WHITE)
                # TODO print to the console what biome the player is in, currently it just overwrites it
                if cell.player_on_cell:
                    color = Fore.WHITE

                symbol = f"{cell.get_symbol():^4}"
                print(f"{color}{symbol}{Style.RESET_ALL}", end="")

            print()
