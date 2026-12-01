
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
    """Represents one square on the game map."""

    terrain: Terrain
    bonuses: ResourceBundle = None
    trader: Trader = None
    player_on_cell: bool = False

    def __init__(
        self,
        terrain: Terrain,
        difficulty: Difficulty,
        max_food: int,
        max_water: int
    ):
        """Generate cell contents based on terrain and difficulty."""

        self.growthSpeed = 0
        self.terrain = terrain
        self.trader = None
        self.player_on_cell = False

        bonus_food = 0
        bonus_water = 0
        bonus_gold = 0

        # Trader spawning
        if random.random() < difficulty.trader_chance:
            if not self.player_on_cell:
                self.trader = self.spawn_trader(difficulty)

        # Food bonus
        if random.random() < difficulty.resource_spawn_chance:
            bonus_food = int(max_food * difficulty.bundle_ratio)

        # Water bonus
        if random.random() < difficulty.resource_spawn_chance:
            bonus_water = int(max_water * difficulty.bundle_ratio)

        # Gold bonus
        if random.random() < difficulty.resource_spawn_chance:
            bonus_gold = max(1, int(3 * difficulty.bundle_ratio))

        self.bonuses = ResourceBundle(
            food=bonus_food,
            water=bonus_water,
            gold=bonus_gold
        )

    @staticmethod
    def spawn_trader(difficulty: Difficulty) -> Trader:
        """Spawn a trader based on the selected difficulty."""

        trader_weights = {
            Difficulty.EASY: [
                (HelpfulTrader, 60),
                (Trader, 35),
                (ImpatientTrader, 5)
            ],

            Difficulty.MEDIUM: [
                (HelpfulTrader, 30),
                (Trader, 45),
                (ImpatientTrader, 25)
            ],

            Difficulty.HARD: [
                (HelpfulTrader, 10),
                (Trader, 35),
                (ImpatientTrader, 55)
            ]
        }

        available_traders = trader_weights[difficulty]

        trader_types = [
            trader_type
            for trader_type, weight in available_traders
        ]

        weights = [
            weight
            for trader_type, weight in available_traders
        ]

        selected_trader = random.choices(
            trader_types,
            weights=weights,
            k=1
        )[0]

        return selected_trader()

    def has_trader(self):
        return self.trader is not None

    def get_symbol(self):
        """Return the symbol for this cell."""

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
