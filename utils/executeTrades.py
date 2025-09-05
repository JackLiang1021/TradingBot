from alpaca.trading import OrderSide
from alpaca.trading.client import TradingClient
from alpaca.trading.requests import MarketOrderRequest
from alpaca.trading.enums import OrderSide, TimeInForce
from utils.accountMethods import AccountMethods
from utils.assetMethods import AssetMethod

class ExecuteTrades:
    def __init__(self, account):
        self.account = account
        self.client = account.getClient()
        self.asset = AssetMethod(self.account)

    def buy(self, symbol: str, amount: float):
        try:
            if self.asset.checkTradable(symbol):
                market_order_data = MarketOrderRequest(
                    symbol=symbol,
                    qty=amount,
                    side=OrderSide.BUY,
                    time_in_force=TimeInForce.DAY
                )
                market_order = self.client.submit_order(
                order_data=market_order_data
               )
                return True

        except Exception as e:
            return False, str(e)

    def sell(self, symbol: str, amount: float):
        try:
            if self.asset.checkTradable(symbol):
                market_order_data = MarketOrderRequest(
                    symbol=symbol,
                    qty=amount,
                    side=OrderSide.SELL,
                    time_in_force=TimeInForce.DAY
                )
                market_order = self.client.submit_order(
                    order_data=market_order_data
                )
                return True

        except Exception as e:
            return False, str(e)

