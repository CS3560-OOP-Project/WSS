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
    bonuses: ResourceBundle = None
    trader: Trader = None
    player_on_cell: bool = False

    def __init__(
        self, terrain: Terrain, difficulty: Difficulty, max_food: int, max_water: int):
        """Create a cell and generate resource bonuses."""

        self.terrain = terrain
        self.trader = None
        self.player_on_cell = False

        bonus_food = 0
        bonus_water = 0
        bonus_gold = 0


        # Decide bonuses
        # Food bonus
        if random.random() < difficulty.resource_spawn_chance:
            bonus_food = int(max_food * difficulty.bundle_ratio)

        # Water bonus
        if random.random() < difficulty.resource_spawn_chance:
            bonus_water = int(max_water * difficulty.bundle_ratio)

        # Gold bonus
        if random.random() < difficulty.resource_spawn_chance:
            bonus_gold = int(1 * difficulty.bundle_ratio)

        # Trader Spawning
        if random.random() < difficulty.trader_chance:
            if self.player_on_cell: return # Handle condition where trader spawns on player
            self.trader = Trader()

        self.bonuses = ResourceBundle(
            food=bonus_food,
            water=bonus_water,
            gold=bonus_gold
        )
    
    def get_symbol(self):
        if self.player_on_cell:
            return "@"

        if self.trader:
            return "T"

        if self.bonuses.food > 0 and self.bonuses.water > 0:
            return "*"

        if self.bonuses.food > 0:
            return "F"

        if self.bonuses.water > 0:
            return "W"

        if self.bonuses.gold > 0:
            return "$"

        return self.terrain.symbol

    def get_bonus(self):
        return self.bonuses
    
    def get_terrain(self):
        return tuple(self.terrain)



