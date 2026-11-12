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

        