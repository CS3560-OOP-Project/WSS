from wss.resources import ResourceBundle
from wss.trader import Trader, TradeOffer, TradeResponse


# Create player and trader resources
player_items = ResourceBundle(
    food=1,
    water=1,
    gold=0
)
print(f'Creating player items {player_items}')
trader_items = ResourceBundle(
    food=1,
    water=3,
    gold=0
)
print(f'Creating trader items {trader_items}')

# Create a trade offer
trade = TradeOffer(
    offered=player_items,
    requested=trader_items
)
print(f'Offer Value: {trade.offered.total_value()}\nRequested Value: {trade.requested.total_value()}')
# Create a trader
trader = Trader()

# Test the trade
print("Trade offer:")
print(trade)

print("\nTrader response:")
print(trader.evaluate(trade))

while trader.evaluate(trade) == TradeResponse.COUNTER:
    print(trader.create_counter_offer(trade))