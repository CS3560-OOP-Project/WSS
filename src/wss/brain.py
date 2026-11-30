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
            if player.water <= player.maxWater * 0.4 and hasattr(vision, "closestWater"):
                path = vision.closestWater()
            elif player.food <= player.maxFood * 0.4 and hasattr(vision, "closestFood"):
                path = vision.closestFood()
            elif hasattr(vision, "easiestPath"):
                path = vision.easiestPath()
            if path:
                moves = getattr(path, "moves", path)
                if len(moves) > 0:
                    chosen_dir = moves[0]
        return chosen_dir

    def makeMove(self, player: Player, vision=None, game_map=None):
        vision = vision or player.vision

        def get_cell(x, y):
            if game_map is None:
                return None
            if hasattr(game_map, "cellAt"):
                return game_map.cellAt(x, y)
            if hasattr(game_map, "get_cell"):
                return game_map.get_cell(x, y)
            return game_map[y][x]

        def in_bounds(x, y):
            if game_map is None:
                return True
            if hasattr(game_map, "in_bounds"):
                return game_map.in_bounds(x, y)
            if hasattr(game_map, "size_x") and hasattr(game_map, "size_y"):
                return 0 <= x < game_map.size_x and 0 <= y < game_map.size_y
            if hasattr(game_map, "width") and hasattr(game_map, "height"):
                return 0 <= x < game_map.width and 0 <= y < game_map.height
            return 0 <= y < len(game_map) and 0 <= x < len(game_map[0])
        
        current_cell = get_cell(player.x, player.y)
        current_terrain = current_cell.terrain if current_cell else Terrain.PLAINS

        # check player stats and rest if need to
        if self.shouldRest(player):
            player.rest(current_terrain)
            return 'REST'

        chosen_dir = self.chooseDirection(player, vision)
        target_x = player.x + chosen_dir.dx
        target_y = player.y + chosen_dir.dy

        #check map bounds
        if not in_bounds(target_x, target_y):
            player.rest(current_terrain)
            return "REST"

        target_cell = get_cell(target_x, target_y)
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
            if player.water <= player.maxWater * 0.6 and hasattr(vision, "closestWater"):
                path = vision.closestWater()
            elif player.food <= player.maxFood * 0.6 and hasattr(vision, "closestFood"):
                path = vision.closestFood()
            elif hasattr(vision, "easiestPath"):
                path = vision.easiestPath()

            if path:
                moves = getattr(path, "moves", path)
                if len(moves) > 0:
                    return moves[0]
        return Direction.E

class AggressiveBrain(Brain):
    'aggressive move east strategy(move east relentlessly until vitals are near 0)'
    def shouldRest(self, player: Player) -> bool:
        return player.strength <= 1 or player.water <= 1 or player.food <= 1

    def chooseDirection(self, player: Player, vision=None) -> Direction:
        return Direction.E

class ResourceSeekingBrain(Brain):
    'resource seeking strategy(prioritize water, food, gold, and traders through vision)'
    def chooseDirection(self, player: Player, vision=None) -> Direction:
        if vision is not None:
            path = None
            if player.water < player.maxWater * 0.7 and hasattr(vision, "closestWater"):
                path = vision.closestWater()
            elif player.food < player.maxFood * 0.7 and hasattr(vision, "closestFood"):
                path = vision.closestFood()
            elif hasattr(vision, "closestGold"):
                path = vision.closestGold()
            elif hasattr(vision, "closestTrader"):
                path = vision.closestTrader()
            elif hasattr(vision, "easiestPath"):
                path = vision.easiestPath()

            if path:
                moves = getattr(path, "moves", path)
                if len(moves) > 0:
                    return moves[0]
        return Direction.E