from .player import Player, Direction

class Brain:
    """Brain cleass that decides the player's action each turn."""

    def make_move(self, player: Player, game_map):
        current_cell = game_map.get_cel(player.x, player.y)

        # check on player stats, if low on energy then rest
        if player.strength <= 2:
            player.rest(current_cell)
            return "REST"

        chosen_dir = Direction.E
        if player.vision is not None:
            #if water or food is low then find resources first
            if player.water < player.max_water * 0.4:
                path = player.vision.closest_water(player, game_map)
            elif player.food < player.max_food * 0.4:
                path = player.vision.closest_food(player, game_map)
            else:
                path = player.vision.easiest_path(player, game_map)

            if path and len(path.moves) > 0:
                chosen_dir = path.moves[0]

        target_x = player.x + chosen_dir.dx
        target_y = player.y + chosen_dir.dy

        #check map bounds
        if not game_map.in_bounds(target_x, target_y):
            player.rest(current_cell)
            return "REST"

        target_cell = game_map.get_cell(target_x, target_y)

        #check if target terrain is passable
        if player.can_enter(target_cell.terrain):
            #deduct costs and update (x, y coords)
            player.move(chosen_dir, target_cell)

            #collect bonus if there
            player.collect(target_cell)

            #if trader present then trade 
            if target_cell.trader is not None:
                self.handle_trade(player, target_cell.trader)

            return f"MOVED_{chosen_dir.label}"
        else:
            #target terrain impassable then rest in current cell
            player.rest(current_cell)
            return "REST"

        def handle_trade(self, player: Player, trader):
            """Trade interaction hook when trader is on the cell"""
            pass