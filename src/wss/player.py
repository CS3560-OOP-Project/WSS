from enum import Enum
from .resources import ResourceBundle
from .terrain import Terrain
from .cell import Cell
from .trader import Trader, TradeOffer, TradeResponse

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
                vision = None, brain = None):
        self.maxStrength = maxStrength
        self.maxWater = maxWater
        self.maxFood = maxFood

        self.symbol = "@"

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

    def fetchInfo(self) -> dict:
        "Return current player stats (used by brain and vision sequence diagram)."
        return {
            "strength": self.strength,
            "water": self.water,
            "food": self.food,
            "gold": self.gold
        }
    def canEnter(self, terrain: Terrain) -> bool:
        "Check [target terrain passable]: verify enough strength, water, and food"
        return (
            self.strength >= terrain.movement
            and self.water >= terrain.water
            and self.food >= terrain.food
        )
    
    def move(self, map, direction: Direction) -> bool:
        "Deduct movement, water, and food costs, then move to the target cell."
        target_x = self.x + direction.dx
        target_y = self.y + direction.dy

        if hasattr(map, "in_bounds"):
            if not map.in_bounds(target_x, target_y):
                return False
        else:
            if not(0 <= target_y < len(map) and 0 <= target_x < len(map[0])):
                return False
        if hasattr(map, "get_cell"):
            current_cell = map.get_cell(self.x, self.y)
            target_cell = map.get_cell(target_x, target_y)
        else:
            current_cell = map[self.y][self.x]
            target_cell = map[target_y][target_x]
        terrain = target_cell.terrain

        if not self.canEnter(terrain):
            return False

        self.strength -= terrain.movement
        self.water -= terrain.water
        self.food -= terrain.food

        current_cell.player_on_cell = False
        target_cell.player_on_cell = True
        self.x = target_x
        self.y = target_y
        return True

    def rest(self, current_terrain: Terrain = Terrain.PLAINS):
        "Rest in current cell, recover +2 strength, pay half food and water cost rate"
        self.strength = min(self.maxStrength, self.strength + 2)
        self.water = max(0, self.water - max(1, current_terrain.water//2))
        self.food = max(0, self.food - max(1, current_terrain.food//2))

    def collect(self, cell: Cell):
        "Collect bonus items(add food, water, gold to player)."
        bonuses = cell.get_bonus()
        if bonuses is not None and not bonuses.is_empty():
            self.food = min(self.maxFood, self.food + bonuses.food)
            self.water = min(self.maxWater, self.water + bonuses.water)
            self.gold += bonuses.gold
            cell.bonuses = ResourceBundle(0,0,0)
            print(
                f"You have collected:"
                f"Food: +{bonuses.food}"
                f"Water: +{bonuses.water}"
                f"Gold: +{bonuses.gold}"
            )
            
    def apply_trade(self, offer: TradeOffer) -> None:
        """Apply an accepted trade offer to the player's resources."""
        self.food = min(self.maxFood, self.food - offer.offered.food + offer.requested.food)
        self.water = min(self.maxWater, self.water - offer.offered.water + offer.requested.water)
        self.gold = self.gold - offer.offered.gold + offer.requested.gold

    def trade(self, trader: Trader) -> bool:
        "start trade negotiate"
        if trader is None or trader.blocked:
            return False

        offered = ResourceBundle(food=1, water=0, gold=1 if self.gold > 0 else 0)
        requested = ResourceBundle(food = 2 if self.food < self.water else 0,
                                water = 2 if self.water <= self.food else 0,
                                gold=0)
        offer = TradeOffer(offered=offered, requested = requested)

        while offer.is_valid(self):
            response = trader.evaluate(offer)
            if response == TradeResponse.ACCEPT:
                self.food = min(self.maxFood, self.food - offer.offered.food + offer.requested.food)
                self.water = min(self.maxWater, self.water - offer.offered.water + offer.requested.water)
                self.gold = self.gold - offer.offered.gold + offer.requested.gold
                return True
            elif response == TradeResponse.COUNTER:
                offer = trader.create_counter_offer(offer)
            else:
                break
        return False
    
    def get_symbol(self):
        return self.symbol

    def set_position(self, x, y):
        self.x = x
        self.y = y

class BalancedPlayer(Player):
    'basic player with the same strength/water/food'
    def __init__(self, maxStrength: int = 12, maxWater: int = 12, maxFood: int = 12, vision=None, brain=None):
        super().__init__(maxStrength, maxWater, maxFood, vision=vision, brain=brain)

class ScoutPlayer(Player):
    'player with high stamina for crossing harder terrains, with smaller food/water capacity'
    def __init__(self, maxStrength: int = 16, maxWater: int = 9, maxFood: int = 9, vision=None, brain=None):
        super().__init__(maxStrength, maxWater, maxFood, vision=vision, brain=brain)

class ToughPlayer(Player):
    'endurance player with alot of food/water reserves, but lower strength'
    def __init__(self, maxStrength: int = 8, maxWater: int = 16, maxFood: int = 16, vision=None, brain=None):
        super().__init__(maxStrength, maxWater, maxFood, vision=vision, brain=brain)