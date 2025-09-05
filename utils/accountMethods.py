from alpaca.trading.client import TradingClient
from alpaca.trading.requests import GetAssetsRequest
from dotenv import load_dotenv
import os


class AccountMethods:
    def __init__(self):
        load_dotenv()
        self.API_KEY = os.getenv("KEY")
        self.API_SECRET = os.getenv("SECRET")
        self.client = TradingClient(self.API_KEY, self.API_SECRET)
        self.account = self.client.get_account()

    def getClient(self):
        return self.client
    def getAccount(self):
        return self.account

    def debug(self):
        pass

    def getAccountCash(self):
        return self.account.get_cash()

    def getAssets(self):
        return self.account.get_assets()

    def getPositions(self):
        return self.account.get_positions()

    def getTrades(self):
        return self.account.get_trades()

    def getTradesByPosition(self):
        return self.account.get_trades_by_position()




