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
    """Represents one square on the game map.

    A cell contains a terrain type and may contain resource bonuses,
    a trader, or the player.
    """
    terrain: Terrain
    bonuses: ResourceBundle = None
    trader: Trader = None
    player_on_cell: bool = False

    def __init__(
        self, terrain: Terrain, difficulty: Difficulty, max_food: int, max_water: int):
        """Create a cell and randomly generate its contents.

        Args:
            terrain: The terrain type for this cell.
            difficulty: Difficulty settings that control spawning.
            max_food: Maximum food capacity used to calculate bonuses.
            max_water: Maximum water capacity used to calculate bonuses.
        """

        self.growthSpeed = 0
        self.terrain = terrain
        self.trader = None
        self.player_on_cell: bool = False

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
            bonus_gold = bonus_gold = max(1, int(2 * difficulty.bundle_ratio))

        # Trader Spawning
        if random.random() < difficulty.trader_chance:
            if self.player_on_cell: return # Handle condition where trader spawns on player
            self.trader = Trader()

        self.bonuses = ResourceBundle(
            food=bonus_food,
            water=bonus_water,
            gold=bonus_gold
        )
    
    def has_trader(self):
        return self.trader is not None

    def get_symbol(self):
        """Return the symbol that should be displayed for this cell.

        The player takes priority over traders, bonuses, and terrain.
        """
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



