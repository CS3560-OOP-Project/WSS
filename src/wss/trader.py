from .resources import ResourceBundle
# from player import Player
from dataclasses import dataclass
from enum import Enum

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
    symbol: str = "🧑‍🌾"
    blocked: bool = False
    round: int = 0
    maxRounds: int = 3


    def evaluate(self, offer: TradeOffer) -> TradeResponse:
        offer_value = offer.offered.total_value()
        request_value = offer.requested.total_value()
        # if the amount of rounds exceeds max rounds, deny trade (cancel trade)
        if self.round >= self.maxRounds or self.blocked:
            print(f'ROUND: {self.round} vs maxROUNDS: {self.maxRounds}')
            self.blocked = True
            return TradeResponse.DENY

        if offer_value >= request_value:
            return TradeResponse.ACCEPT

        self.round = self.round + 1
        return TradeResponse.COUNTER

    def create_counter_offer(self, offer: TradeOffer) -> TradeOffer:
        """Create a revised offer."""
        # TODO WORK ON THIS
        counter_resources = ResourceBundle(
            food=offer.offered.food + 1,
            water=offer.offered.water,
            gold=offer.offered.gold
        )

        return TradeOffer(
            offered=counter_resources,
            requested=offer.requested
        )
        


@dataclass
class HelpfulTrader(Trader):
    maxRounds: int = 4


@dataclass
class ImpatientTrader(Trader):
    maxRounds: int = 2



