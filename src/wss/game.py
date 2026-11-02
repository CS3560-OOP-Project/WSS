from enum import Enum


class Difficulty(Enum):
    """Represents the difficulty level and its game bonuses."""

    # NUMBER, Resource Bonus Chance, TRADER CHANCE
    EASY = (1, 0.2, 0.05)
    MEDIUM = (2, 0.12, 0.03)
    HARD = (3, 0.07, 0.02)

    def __init__(
        self,
        number: int,
        resource_bonus_chance: float,
        trader_chance: float
    ):
        """Initialize a difficulty level."""
        self.number = number
        self.resource_bonus_chance = resource_bonus_chance
        self.trader_chance = trader_chance

    def __str__(self):
        return str(self.value[0])

    
    def get_resource_bonus_chance(self):
        return self.resource_bonus_chance

    def get_trader_chance(self) -> float:
        return self.trader_chance


# class Game:
#     def __init__(player, map):
#         self.status = "Startup"
#         self.player = player
#         self.map = Map


    
