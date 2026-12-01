from .resources import ResourceBundle
from dataclasses import dataclass
from enum import Enum
import math

@dataclass
class TradeOffer:
    offered: ResourceBundle
    requested: ResourceBundle

    def is_valid(self, player) -> bool:
        """Check whether the player can afford the offer."""
        return (
            player.food >= self.offered.food
            and player.water >= self.offered.water
            and player.gold >= self.offered.gold
        )


class TradeResponse(Enum):
    ACCEPT = "accepted"
    DENY = "denied"
    COUNTER = "counter"


@dataclass
class Trader:
    symbol: str = "T"
    blocked: bool = False
    round: int = 0
    maxRounds: int = 3

    # < 1.0 = Generous
    # 1.0 = Fair
    # > 1.0 = Greedy
    fairness: float = 0.75

    def evaluate(self, offer: TradeOffer) -> TradeResponse:
        """Determine whether to accept, deny, or counter an offer."""

        offer_value = offer.offered.total_value()
        request_value = offer.requested.total_value()

        if self.round >= self.maxRounds or self.blocked:
            self.blocked = True
            return TradeResponse.DENY

        # Calculate how much the trader expects to receive.
        expected_value = request_value * self.fairness

        if offer_value >= expected_value:
            return TradeResponse.ACCEPT

        self.round += 1
        return TradeResponse.COUNTER

    def create_counter_offer(self, offer: TradeOffer) -> TradeOffer:
        """Create a counter-offer based on the trader's fairness."""

        offered_value = offer.offered.total_value()
        requested_value = offer.requested.total_value()

        # Apply trader personality to the requested value.
        target_value = math.ceil(requested_value * self.fairness)

        shortfall = max(0, target_value - offered_value)

        if shortfall == 0:
            return offer

        # Distribute the shortfall across resources.
        # Gold is worth 3 points, food/water are worth 1.
        gold_increase = shortfall // 3
        remaining = shortfall % 3

        food_increase = (remaining + 1) // 2
        water_increase = remaining // 2

        counter_resources = ResourceBundle(
            food=offer.offered.food + food_increase,
            water=offer.offered.water + water_increase,
            gold=offer.offered.gold + gold_increase
        )

        return TradeOffer(
            offered=counter_resources,
            requested=offer.requested
        )


@dataclass
class HelpfulTrader(Trader):
    maxRounds: int = 4
    fairness: float = 0.40


@dataclass
class ImpatientTrader(Trader):
    maxRounds: int = 2
    fairness: float = 1.15
