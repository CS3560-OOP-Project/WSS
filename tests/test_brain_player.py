from wss.cell import Cell
from wss.terrain import Terrain
from wss.game import Difficulty
from wss.resources import ResourceBundle
from wss.trader import HelpfulTrader
from wss.player import Player, Direction
from wss.brain import Brain

def build_test_map():
    "create a 4x4 plains map with bonus, trader, and an impasable mountain "
    grid = [[Cell(Terrain.PLAINS, Difficulty.EASY, 20, 20) for _ in range(4)] for _ in range(4)]
    for row in grid:
        for cell in row:
            for cell in row:
                cell.bonuses = ResourceBundle(0, 0, 0)

    #cell (1,0): bonus items and trader
    grid[0][1].bonuses = ResourceBundle(food=4, water=4, gold=2)
    grid[0][1].trader = HelpfulTrader()

    #cell (2, 0): mountain (movement = 4, food = 2, water = 2)
    grid[0][2] = Cell(Terrain.MOUNTAIN, Difficulty.EASY, 20, 20)
    grid[0][2].bonuses = ResourceBundle(0, 0, 0)
    return grid

def run_tests():
    game_map = build_test_map()
    brain = Brain()
    player = Player(maxStrength=10, maxWater=10, maxFood=10, brain=brain)

    print("---Initial State---")
    print(f'Position:{player.position()}, Stats: {player.fetchInfo()}')

    #test 1: move east onto (1,0), collect bonus, and trade with trader
    print('\n--- Test 1: Passable Move + bonus pickup + trader interaction ---')
    action_1 = brain.make_move(player, game_map=game_map)
    print(f'action taken: {action_1}')
    print(f'position: {player.position()}, stats: {player.fetchInfo()}')
    assert player.position() == (1, 0), 'player should have moved to (1, 0)'
    assert action_1 == 'MOVED_E', f'Expected MOVED_E, got {action_1}'

    #test 2: impassable terrain fallback = rest in current cell
    #set strengh to 3 so mountain is impassable, while above the <=2 rest threshold
    print('\n--- Test 2: impassable terrain Fallback (Mountain cost 4 > strength 3) ---')
    player.strength = 3
    action_2 = brain.make_move(player, game_map=game_map)
    print(f'action taken: {action_2}')
    print(f'position: {player.position()}, Stats: {player.fetchInfo()}')
    assert action_2 == 'REST', f'Expected REST when target terrain is impassable, got {action_2}'
    assert player.position() == (1, 0), 'player should stay at (1, 0) when resting'
    assert player.strength == 5, 'strength should increase by +2 after resting'

    #test 3: low energy/resource check = rest immediatly before scanning vision
    print('\n--- Test 3: Critically Low Vitals -> immediate rest ---')
    player.strength = 1
    action_3 = brain.make_move(player, game_map = game_map)
    print(f'Action taken: {action_3}')
    print(f'Position:{player.position()}, stats: {player.fetchInfo()}')
    assert action_3 == 'REST', f'expected REST when strength <= 2, got {action_3}'

    #test 4: direct player method checks (canEnter and move)
    print ('\n ---Test 4: direct player methods ---')
    assert player.canEnter(Terrain.PLAINS) is True, 'Should be able to enter plains'
    player.strength = 2
    assert player.canEnter(Terrain.MOUNTAIN) is False, "Should not enter mountain with 2 strength"

    print('\nall brain and player tests passed')

if __name__ == "__main__":
    run_tests()
