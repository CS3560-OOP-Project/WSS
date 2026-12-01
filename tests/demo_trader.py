
from wss.resources import ResourceBundle
from wss.trader import (
    Trader,
    HelpfulTrader,
    ImpatientTrader,
    TradeOffer,
    TradeResponse
)


def print_bundle(label, bundle):
    print(
        f"{label}: "
        f"Food={bundle.food}, "
        f"Water={bundle.water}, "
        f"Gold={bundle.gold}"
    )


def run_trade_demo(trader, player_items, trader_items):
    """Demonstrate a negotiation with a specific trader."""

    print("\n" + "=" * 50)
    print(f"TRADER TYPE: {trader.__class__.__name__}")
    print(f"Fairness: {trader.fairness}")
    print(f"Maximum Rounds: {trader.maxRounds}")
    print("=" * 50)

    trade = TradeOffer(
        offered=player_items,
        requested=trader_items
    )

    print("\nInitial Trade Offer:")
    print_bundle("Player gives", trade.offered)
    print_bundle("Player receives", trade.requested)

    print(f"\nOffer Value: {trade.offered.total_value()}")
    print(f"Requested Value: {trade.requested.total_value()}")

    while True:
        response = trader.evaluate(trade)

        print(f"\nTrader Response: {response.value.upper()}")

        if response == TradeResponse.ACCEPT:
            print("\nTrade accepted!")
            print_bundle("Player gives", trade.offered)
            print_bundle("Player receives", trade.requested)
            break

        elif response == TradeResponse.DENY:
            print("\nTrade rejected!")
            break

        elif response == TradeResponse.COUNTER:
            counter = trader.create_counter_offer(trade)

            print("\nTrader Counter-Offer:")
            print_bundle("Player gives", counter.offered)
            print_bundle("Player receives", counter.requested)

            print(f"Counter Value: {counter.offered.total_value()}")
            print(f"Requested Value: {counter.requested.total_value()}")

            # Automatically submit the counter-offer.
            print("\nSubmitting counter-offer...")
            trade = counter


def main():
    # Player's initial resources
    player_items = ResourceBundle(
        food=1,
        water=0,
        gold=0
    )

    # Resources requested from the trader
    trader_items = ResourceBundle(
        food=0,
        water=10,
        gold=0
    )

    print("INITIAL RESOURCES")
    print_bundle("Player items", player_items)
    print_bundle("Trader items", trader_items)

    # Test all trader personalities
    traders = [
        HelpfulTrader(),
        Trader(),
        ImpatientTrader()
    ]

    for trader in traders:
        run_trade_demo(
            trader,
            player_items,
            trader_items
        )


if __name__ == "__main__":
    main()
