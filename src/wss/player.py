from enum import Enum

class Direction(Enum):
    N = (0, -1, "N")
    NE = (1, -1, "NE")
    E = (1, 0, "E")
    SE = (1, 1, "SE")
    S = (0, 1, "S")
    SW = (-1, 1, "SW")
    W = (-1, 0, "W")
    NW = (-1, -1, "NW")

    def __init__(self, dx: int, dy: int, short: str):
        self.dx, self.dy, self.short = dx, dy, short

class Player:
    def __init__(self, maxStrength: int, maxWater: int, maxFood: int, 
                 vision: Vision, brain: Brain):
        self.maxStrength = maxStrength
        self.maxWater = maxWater
        self.maxFood = maxFood

        self.strength = maxStrength
        self.water = maxWater
        self.food = maxFood
        self.gold = 0
        self.x = 0
        self.y = 0

        self.vision = vision
        self.brain = brain

    def position(self) -> tuple[int, int]:
        return self.x, self.y
    
    def move(map: Map, direction: Direction):
        raise NotImplemented