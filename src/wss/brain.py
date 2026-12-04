from .player import Player, Direction
from .terrain import Terrain

class Brain:
    """Brain class that decides the player's action each turn."""

    def shouldRest(self, player: Player) -> bool:
        'Return true is player vitals are low enough to prioritize rest'
        return player.strength <= 2 or player.water <= 1 or player.food <= 1
        
    def chooseDirection(self, player: Player, vision = None) -> Direction:
        'choose the next movement direction using vision paths or default eastward step'
        chosen_dir = Direction.E
        if vision is not None:
            path = None
            if player.water <= player.maxWater * 0.4:
                path = vision.closestWater()
            elif player.food <= player.maxFood * 0.4:
                path = vision.closestFood()
            else:
                path = vision.easiestPath()
            if path:
                return path[0]
        return Direction.E

    def makeMove(self, player: Player, vision=None, game_map=None):
        vision = vision or player.vision
        current_cell = game_map.get_cell(player.x, player.y) if game_map else None
        current_terrain = current_cell.terrain if current_cell else Terrain.PLAINS

        # check player stats and rest if need to
        if self.shouldRest(player):
            player.rest(current_terrain)
            return 'REST'

        chosen_dir = self.chooseDirection(player, vision)
        target_x = player.x + chosen_dir.dx
        target_y = player.y + chosen_dir.dy

        #check map bounds
        if game_map is not None and not game_map.in_bounds(target_x, target_y):
            player.rest(current_terrain)
            return "REST"

        target_cell = game_map.get_cell(target_x, target_y) if game_map else None
        target_terrain = target_cell.terrain if target_cell else Terrain.PLAINS

        #check if target terrain is passable
        if not player.canEnter(target_terrain):
            player.rest(current_terrain)
            return "REST"

        player.move(game_map, chosen_dir)

        #if trader present then trade 
        if target_cell is not None:
            if not target_cell.get_bonus().is_empty():
                player.collect(target_cell)

            if target_cell.trader is not None:
                player.trade(target_cell.trader)

        return f"MOVED_{chosen_dir.short}"

    make_move = makeMove

class CautiousBrain(Brain):
    'cautious brain(rests early and seeks water/food before reserves drop low)'

    def shouldRest(self, player: Player) -> bool:
        return(
            player.strength <= player.maxStrength * 0.4
            or player.water <= player.maxWater * 0.3
            or player.food <= player.maxFood * 0.3
        )

    def chooseDirection(self, player: Player, vision=None) -> Direction:
        if vision is not None:
            path = None
            if player.water <= player.maxWater * 0.6:
                path = vision.closestWater()
            elif player.food <= player.maxFood * 0.6:
                path = vision.closestFood()
            else:
                path = vision.easiestPath()

            if path:
                return path[0]
        return Direction.E

class AggressiveBrain(Brain):
    'aggressive move east strategy'
    def shouldRest(self, player: Player) -> bool:
        return player.strength <= 1 or player.water <= 1 or player.food <= 1

    def chooseDirection(self, player: Player, vision=None) -> Direction:
        return Direction.E

class ResourceSeekingBrain(Brain):
    'resource seeking strategy(prioritize water, food, gold, and traders through vision)'
    def chooseDirection(self, player: Player, vision=None) -> Direction:
        if vision is not None:
            path = None
            if player.water < player.maxWater * 0.7:
                path = vision.closestWater()
            elif player.food < player.maxFood * 0.7:
                path = vision.closestFood()
            else:
                path = ( vision.closestGold()
                or vision.closestTrader()
                or vision.easiestPath())

            if path:
                return path[0]
        return Direction.E