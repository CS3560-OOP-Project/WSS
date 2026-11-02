from enum import Enum


class Difficulty(Enum):
    """Represents the difficulty level and its game bonuses."""

    # NUMBER, Resource Bonus Chance, TRADER CHANCE, Bundle Ratio
    # Bundle ratio is used to calculate how much items are in a given bundle based on max stats (food,water)
    EASY =      (1, 0.20, 0.05, 0.60)
    MEDIUM =    (2, 0.12, 0.03, 0.40)
    HARD =      (3, 0.07, 0.02, 0.25)

    def __init__(
        self,
        number: int,
        resource_spawn_chance: float,
        trader_chance: float,
        bundle_ratio: float
    ):
        """Initialize a difficulty level."""
        self.number = number
        self.resource_spawn_chance = resource_spawn_chance
        self.trader_chance = trader_chance
        self.bundle_ratio = bundle_ratio

    def __str__(self):
        return str(self.value[0])

    


# class Game:
#     def __init__(player, map):
#         self.status = "Startup"
#         self.player = player
#         self.map = Map


    
