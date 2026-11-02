from .resources import ResourceBundle
from .trader import Trader, HelpfulTrader, ImpatientTrader
from .terrain import Terrain
from dataclasses import dataclass
from .game import Difficulty
import random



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
        if random.random() < difficulty.resource_bonus_chance:
            bonus_food = int(max_food * 0.20)

        # Water bonus
        if random.random() < difficulty.resource_bonus_chance:
            bonus_water = int(max_water * 0.20)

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
