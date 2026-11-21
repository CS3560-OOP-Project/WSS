from .player import Player, Direction
from .terrain import Terrain

class Brain:
    """Brain cleass that decides the player's action each turn."""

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
            if hasattr(game_map, "width") and hasattr(game_map, "height"):
                return 0 <= x < game_map.width and 0 <= y < game_map.height
            return 0 <= y < len(game_map) and 0 <= x < len(game_map[0])
        
        current_cell = get_cell(player.x, player.y)
        current_terrain = current_cell.terrain if current_cell else Terrain.PLAINS

        # check on player stats, if low on energy then rest
        if player.strength <= 2 or player.water <= 1 or player.food <= 1:
            player.rest(current_terrain)
            return "REST"

        chosen_dir = Direction.E
        if player.vision is not None:
            path = None
            if player.water < player.max_water * 0.4 and hasattr(vision, "closestWater"):
                path = player.vision.closest_water(player, game_map)
            elif player.food < player.max_food * 0.4 and hasattr(vision, "closestFood"):
                path = player.vision.closest_food(player, game_map)
            elif hasattr(vision, "easiestPath"):
                path = player.vision.easiest_path(player, game_map)

            if path:
                moves = getattr(path, "moves", path)
                if len(moves)> 0:
                    chosen_dir = path.moves[0]

        target_x = player.x + chosen_dir.dx
        target_y = player.y + chosen_dir.dy

        #check map bounds
        if not in_bounds(target_x, target_y):
            player.rest(current_cell)
            return "REST"

        target_cell = get_cell(target_x, target_y)
        target_terrain = target_cell.terrain if target_cell else Terrain.PLAINS

        #check if target terrain is passable
        if not player.canEnter(target_terrain):
            player.move(game_map, chosen_dir)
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
