from .cell import Cell
from .game import Difficulty
from .terrain import Terrain
from .player import Player

from colorama import Fore, Style, init, Back

import random, math

init(autoreset=True)

BIOME_COLORS = {
    "FOREST": Fore.GREEN,
    "DESERT": Fore.YELLOW,
    "MOUNTAIN": Fore.WHITE,
    "PLAINS": Fore.LIGHTGREEN_EX,
    # "WATER": Fore.BLUE,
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
                row.append(
                    Cell(
                        terrain=None, 
                        difficulty=difficulty, 
                        max_food=10, 
                        max_water=10
                    )
                )

            self.map.append(row)

        self.generateBiomes(difficulty)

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
        cell_width = 4

        for row in self.map:
            for cell in row:
                symbol = cell.get_symbol()

                # Default color is the terrain color
                style = BIOME_COLORS.get(
                    cell.terrain.name,
                    Fore.WHITE
                )

                # Special objects take priority over terrain
                if cell.player_on_cell:
                    style = Fore.WHITE + Style.BRIGHT

                elif cell.trader:
                    style = Fore.BLACK + Back.YELLOW

                elif cell.bonuses.food > 0 and cell.bonuses.water > 0:
                    style = Fore.LIGHTMAGENTA_EX + Style.BRIGHT

                elif cell.bonuses.food > 0:
                    style = Fore.LIGHTRED_EX + Style.BRIGHT

                elif cell.bonuses.water > 0:
                    style = Fore.LIGHTCYAN_EX + Style.BRIGHT

                elif cell.bonuses.gold > 0:
                    style = Fore.LIGHTYELLOW_EX + Style.BRIGHT

                left_padding = (cell_width - len(symbol)) // 2
                right_padding = cell_width - len(symbol) - left_padding

                print(
                    " " * left_padding
                    + style
                    + symbol
                    + Style.RESET_ALL
                    + " " * right_padding,
                    end=""
                )

            print()


    def print_legend(self):
        print()
        print(Fore.CYAN + Style.BRIGHT + "LEGEND" + Style.RESET_ALL)

        print(
            f"Terrain: "
            f"{BIOME_COLORS['FOREST']}F{Style.RESET_ALL} Forest   "
            f"{BIOME_COLORS['DESERT']}D{Style.RESET_ALL} Desert   "
            f"{BIOME_COLORS['MOUNTAIN']}M{Style.RESET_ALL} Mountain   "
            f"{BIOME_COLORS['PLAINS']}P{Style.RESET_ALL} Plains   "
            f"{BIOME_COLORS['SWAMP']}S{Style.RESET_ALL} Swamp"
        )

        print(
            f"Items:   "
            f"{Fore.WHITE + Style.BRIGHT}@{Style.RESET_ALL} Player   "
            f"{Fore.BLACK + Back.YELLOW}T{Style.RESET_ALL} Trader   "
            f"{Fore.LIGHTRED_EX + Style.BRIGHT}F{Style.RESET_ALL} Food   "
            f"{Fore.LIGHTCYAN_EX + Style.BRIGHT}W{Style.RESET_ALL} Water   "
            f"{Fore.LIGHTYELLOW_EX + Style.BRIGHT}${Style.RESET_ALL} Gold   "
            f"{Fore.LIGHTMAGENTA_EX + Style.BRIGHT}*{Style.RESET_ALL} Food/Water"
        )

    def pickTerrain(self, difficulty: Difficulty):

        terrainList = list(Terrain)
        terrainWeights = []

        for terrain in terrainList:
            cost = terrain.movement + terrain.food + terrain.water
            weight = (cost ** difficulty.terrain_weight_modifier)
            terrainWeights.append(weight)
        return random.choices(terrainList, weights=terrainWeights)[0]

    def findEmptyNeighbors(self, x: int, y: int):
        validTiles = []
        neighbors = [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]

        for x, y in neighbors:
            if self.in_bounds(x, y) and self.map[y][x].terrain is None:
                validTiles.append((x, y))
        return validTiles

    def generateBiomes(self, difficulty:Difficulty):
        availableTiles = self.size_x * self.size_y
        numOfSeeds = math.ceil(availableTiles / random.randrange(8,14))

        for _ in range(numOfSeeds):
            x = random.randrange(self.size_x)
            y = random.randrange(self.size_y)
            seed = self.map[y][x]

            if seed.terrain is None:
                availableTiles -= 1

            seed.terrain = self.pickTerrain(difficulty)
            seed.speed = random.uniform(0.1, 1)

        while availableTiles > 0:
            occupied = []

            for y in range(self.size_y):
                for x in range(self.size_x):
                    cell = self.map[y][x]
                    if cell.terrain is not None and random.random() < cell.speed:
                        openTiles = self.findEmptyNeighbors(x, y)
                        if openTiles:
                            openX, openY = random.choice(openTiles)
                            occupied.append((openX, openY, cell))

            for openX, openY, cell, in occupied:
                target = self.map[openY][openX]
            
                if target.terrain is None:
                    target.terrain = cell.terrain
                    target.speed = cell.speed
                    availableTiles -= 1