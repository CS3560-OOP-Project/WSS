from .cell import Cell
from .game import Difficulty
from .terrain import Terrain

class Map:
    def __init__(self, difficulty: Difficulty, size:int ):
        
        # Initialize the map
        self.map = [] 
        for y in range(size):
            row = []
            for x in range(size):
                #TODO Custom Terrain randomness
                row.append(
                    Cell(Terrain.DESERT, Difficulty.EASY, 10, 10)
                )

            self.map.append(row)

    def print_map(self):
        for y in range(0,len(self.map)):
            for x in range(0,len(self.map[0])):

                print(f"{self.map[y][x].get_symbol():^4}", end="")
            print()
