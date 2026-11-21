from .cell import Cell
from .game import Difficulty
from .terrain import Terrain
from .player import Player
class Map:
    def __init__(self, difficulty: Difficulty, size:int ):
        
        # Initialize the map
        self.map: list(list(Cell)) = [] 
        self.size = size
        
        for y in range(size):
            row = []
            for x in range(size):
                #TODO Custom Terrain randomness
                row.append(
                    Cell(Terrain.DESERT, Difficulty.EASY, 10, 10)
                )

            self.map.append(row)

    def in_bounds(self, x, y):
        return (
            0 <= x < self.size
            and 0 <= y < self.size
        )
    
    def get_cell(self, x, y) -> Cell:
        return self.map[y][x]

    def place_player(self, player:Player, x:int, y:int):
        if not self.in_bounds(x, y):
            raise ValueError("Player position is outside the map.")

        player.set_position(x, y)
        self.get_cell(x, y).player_on_cell = True

    def print_map(self):
        for y in range(0,len(self.map)):
            for x in range(0,len(self.map[0])):

                print(f"{self.map[y][x].get_symbol():^4}", end="")
            print()
