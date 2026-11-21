from wss.cell import Cell
from wss.terrain import Terrain
from wss.game import Difficulty
from wss.resources import ResourceBundle
from wss.trader import HelpfulTrader
from wss.player import Player, Direction, BalancedPlayer, ScoutPlayer, ToughPlayer
from wss.brain import Brain
from wss.brain import Brain, CautiousBrain, AggressiveBrain, ResourceSeekingBrain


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

# for now to test cases until vision.py is done
class MockVision:
    def closestWater(self):
        return [Direction.S]
    def closestFood(self):
        return [Direction.SE]
    def closestGold(self):
        return [Direction.NE]
    def easiestPath(self):
        return [Direction.E]

def test_brain_strategies():
    print('\n --- Test 5: brain strategy subclasses ---')
    game_map = build_test_map()
    vision = MockVision()

    #cautious brain rests early when strength <= 40%
    cautious_p = Player(10, 10, 10, vision = vision, brain = CautiousBrain())
    cautious_p.strength = 4
    assert cautious_p.brain.makeMove(cautious_p, game_map=game_map) == "REST"

    #aggressive brain moves east when strength is low
    aggressive_p = Player(10, 10, 10, vision=vision, brain=AggressiveBrain())
    aggressive_p.strength = 2
    assert aggressive_p.brain.makeMove(aggressive_p, game_map=game_map) == "MOVED_E"

    # resourceseeking brain follows vision towards gold when vitals are high
    seeker_p = Player(10, 10, 10, vision=vision, brain=ResourceSeekingBrain())
    seeker_p.x, seeker_p.y = 1, 1  # Start at (1, 1) so NE -> (2, 0) is in bounds
    assert seeker_p.brain.makeMove(seeker_p, game_map=game_map) in ("MOVED_NE", "REST")
    
    print("all brain subclass tests passed")

def test_player_types():
    print("\n--- Test 6: Player Type Subclasses (Issue #13) ---")
    balanced = BalancedPlayer(brain=Brain())
    scout = ScoutPlayer(brain=AggressiveBrain())
    hardy = ToughPlayer(brain=CautiousBrain())

    assert balanced.fetchInfo() == {"strength": 12, "water": 12, "food": 12, "gold": 0}
    assert scout.fetchInfo() == {"strength": 16, "water": 9, "food": 9, "gold": 0}
    assert hardy.fetchInfo() == {"strength": 8, "water": 16, "food": 16, "gold": 0}

    # make sure each subclass turns correctly with its brain
    game_map = build_test_map()
    assert scout.brain.makeMove(scout, game_map=game_map) == "MOVED_E"
    assert hardy.brain.makeMove(hardy, game_map=game_map) == "MOVED_E"

    print("all player type subclasses passed")

if __name__ == "__main__":
    run_tests()
    test_brain_strategies()
    test_player_types()
