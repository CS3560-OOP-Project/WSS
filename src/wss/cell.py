from .resources import ResourceBundle
from .trader import Trader, HelpfulTrader, ImpatientTrader
from .terrain import Terrain
from dataclasses import dataclass
from .game import Difficulty
from enum import Enum

import random
import math

@dataclass
class Cell:
    terrain: Terrain
    bonuses: ResourceBundle
    trader: Trader = None
    playerOnCell: bool = False

    def __init__(
        self, terrain: Terrain, difficulty: Difficulty, max_food: int, max_water: int):
        """Create a cell and generate resource bonuses."""

        self.terrain = terrain
        self.trader = None
        self.player_on_cell = False

        bonus_food = 0
        bonus_water = 0

        # Food bonus
        if random.random() < difficulty.resource_spawn_chance:
            bonus_food = int(max_food * difficulty.bundle_ratio)

        # Water bonus
        if random.random() < difficulty.resource_spawn_chance:
            bonus_water = int(max_water * difficulty.bundle_ratio)

        self.bonuses = ResourceBundle(
            food=bonus_food,
            water=bonus_water
        )
    
    def get_symbol(self):
        return self.terrain.symbol

    def get_bonus(self):
        return self.bonuses
    
    def get_terrain(self):
        return tuple(self.terrain)

    def playerOnCell(self):
       return self.playerOnCell 
