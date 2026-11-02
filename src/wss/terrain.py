from enum import Enum

class Terrain(Enum):
    """Represents different types of terrain on the game map.

    Each terrain type contains a symbol, display name, movement cost,
    food cost, and water cost.
    """
    # SYMBOL, NAME, MOVEMENT COST, FOOD COST, WATER COST
    PLAINS = (".", "Plains", 1, 1, 1)
    FOREST = ("🌲", "Forest", 2, 1, 1)
    MOUNTAIN = ("⛰️", "Mountain", 4, 2, 2)
    DESERT = ("🏜️", "Desert", 2, 2, 4)
    SWAMP = ("S", "Swamp", 3, 3, 3)

    def __init__(self, symbol, name, movement, food, water):
        self.symbol = symbol
        self.display_name = name
        self.movement = movement
        self.food = food
        self.water = water

    """Return the terrain attributes as an iterator.

        Returns:
            An iterator containing the symbol, name, movement cost,
            food cost, and water cost.
    """
    def __iter__(self):
        return iter((
            self.symbol,
            self.display_name,
            self.movement,
            self.food,
            self.water
        ))
