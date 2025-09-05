from alpaca.trading.client import TradingClient
from alpaca.trading.requests import GetAssetsRequest

from utils.accountMethods import AccountMethods

class AssetMethod:
    def __init__(self, account):
        self.client = account.getClient()

    def checkTradable(self, symbol: str) -> bool:
        try:
            symbol = symbol.upper()
            asset = self.client.get_asset(symbol)
            return asset.tradable
        except Exception as e:

            print(e)
            return False