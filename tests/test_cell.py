from wss.cell import Cell 
from wss.resources import ResourceBundle
from wss.terrain import Terrain
from wss.game import Difficulty


tempMap = []

for y in range(10):
    row = []

    for x in range(10):
        row.append(
            Cell(Terrain.DESERT, Difficulty.EASY, 10, 10)
        )

    tempMap.append(row)

# Place a random Plains at (2,1) (X,Y)
tempMap[1][2] = Cell(Terrain.PLAINS, Difficulty.EASY, 10, 10)

for y in range(10):
    for x in range(10):
        print(f"{tempMap[y][x].get_symbol():^4}", end="")
    print()