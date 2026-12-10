from enum import Enum
from colorama import Fore, Style, init, Back
from .resources import ResourceBundle
from .trader import TradeOffer, TradeResponse

class Difficulty(Enum):
    """Represents the difficulty level and its game bonuses."""

    # NAME, Resource Bonus Chance, TRADER CHANCE, Bundle Ratio, Terrain Weight Modifier
    # Bundle ratio is used to calculate how much items are in a given bundle based on max
    #  stats (food,water)
    EASY =      ("EASY",    0.20, 0.05, 0.60, -1.50)
    MEDIUM =    ("MEDIUM",  0.12, 0.03, 0.40, -0.75)
    HARD =      ("HARD",    0.07, 0.02, 0.25, -0.10)

    def __init__(
        self,
        number: int,
        resource_spawn_chance: float,
        trader_chance: float,
        bundle_ratio: float,
        terrain_weight_modifier: float
    ):
        """Initialize a difficulty level."""
        self.number = number
        self.resource_spawn_chance = resource_spawn_chance
        self.trader_chance = trader_chance
        self.bundle_ratio = bundle_ratio
        self.terrain_weight_modifier = terrain_weight_modifier

    def __str__(self):
        # Returns the difficulty name
        return str(self.value[0])

    


class Game:
    def __init__(self, player, game_map):
        self.status = "Startup"
        self.player = player
        self.game_map = game_map

        # Start the player on the west and middle
        self.game_map.place_player(
            self.player,
            x=0,
            y=self.game_map.size_y // 2
        )

    def move_player(self, direction):
        """Move the player if the destination is valid and affordable."""
        current_x, current_y = self.player.position()

        # Calculate the destination coordinates.
        new_x = current_x + direction.dx
        new_y = current_y + direction.dy

        # Check map boundaries and terrain cost.
        if not self.game_map.in_bounds(new_x, new_y):
            return "You cannot leave the map."

        destination = self.game_map.get_cell(new_x, new_y)

        if not self.player.can_enter(destination.terrain):
            return "The player cannot afford this terrain."

        # Apply terrain costs, update position, and collect items.
        self.player.enter_terrain(destination.terrain)
        self.player.set_position(new_x, new_y)

        return self.player.collect_items(destination.items)

    def player_is_on_trader_cell(self) -> bool:
        x, y = self.player.position()
        current_cell = self.game_map.get_cell(x, y)

        return current_cell.has_trader()

    def print_map(self):
        self.game_map.print_map()
    def print_legend(self):
        self.game_map.print_legend()
        

    def print_player_data(self):
        x, y = self.player.position()
        current_cell = self.game_map.get_cell(x, y)
        biome = current_cell.terrain.display_name

        print()
        print(Fore.CYAN + Style.BRIGHT + "PLAYER STATUS" + Style.RESET_ALL)
        print("+-----------------------------+")
        print(f"| Biome:    {biome:<17} |")
        print(f"| Position: {f'({x}, {y})':<17} |")
        print(f"| Food:     {f'{self.player.food}/{self.player.maxFood}':<17} |")
        print(f"| Water:    {f'{self.player.water}/{self.player.maxWater}':<17} |")
        print(f"| Strength: {f'{self.player.strength}/{self.player.maxStrength}':<17} |")
        print(f"| Gold:     {self.player.gold:<17} |")
        print("+-----------------------------+")

    def current_trader(self):
        """Return the trader at the player's current cell, if one exists."""
        x, y = self.player.position()
        cell = self.game_map.get_cell(x, y)
        return cell.trader if cell.has_trader() else None

    def print_bundle(self, label, bundle) -> None:
        print(f"{label}: food={bundle.food}, water={bundle.water}, gold={bundle.gold}")

    def ask_resource_bundle(self, prompt: str):
        print(prompt)
        while True:
            try:
                food = int(input("  Food: "))
                water = int(input("  Water: "))
                gold = int(input("  Gold: "))
                if min(food, water, gold) < 0:
                    raise ValueError
                return ResourceBundle(food=food, water=water, gold=gold)
            except ValueError:
                print("Enter non-negative whole numbers.")

    
    def run_trade(self) -> None:
        """Run a negotiation between the player and the current trader."""

        trader = self.current_trader()

        if trader is None:
            print("There is no trader on this cell.")
            return

        if trader.blocked:
            print("This trader will not negotiate any further.")
            return

        # Reset the negotiation for this encounter.
        trader.round = 0
        print(f"You are trading with a trader [{trader.__class__.__name__}]")

        while not trader.blocked:
            offered = self.ask_resource_bundle("What will you offer?")
            requested = self.ask_resource_bundle("What do you want in return?")

            offer = TradeOffer(offered=offered, requested=requested)

            while True:
                self.print_bundle("Your offer", offer.offered)
                self.print_bundle("Requested", offer.requested)
                print()

                if not offer.is_valid(self.player):
                    print("You cannot afford that offer.")
                    break

                response = trader.evaluate(offer)

                if response == TradeResponse.ACCEPT:
                    self.player.apply_trade(offer)
                    print("Trade completed!")
                    return

                if response == TradeResponse.DENY:
                    print("The trader rejected the trade.")
                    return

                # Let the player decide whether to accept the counter-offer.
                counter = trader.create_counter_offer(offer)

                print("The trader made a counter-offer:")
                self.print_bundle("You give", counter.offered)
                self.print_bundle("You receive", counter.requested)

                decision = input(
                    "Accept the counter-offer? (y/n): "
                ).strip().lower()

                print()

                if decision == "y":
                    if not counter.is_valid(self.player):
                        print("You cannot afford the counter-offer.")
                        break

                    self.player.apply_trade(counter)
                    print("Trade completed!")
                    return

                print("Counter-offer declined.")

                if trader.round >= trader.maxRounds:
                    trader.blocked = True
                    print("The trader is tired of negotiating.")
                    return

                print("\nThe trader is willing to hear another offer!")
                break

        print("The trader will not negotiate any further.")