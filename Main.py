from utils.accountMethods import AccountMethods
from utils.assetMethods import AssetMethod
from utils.executeTrades import ExecuteTrades


account = AccountMethods()
executeTrades = ExecuteTrades(account)

executeTrades.buy("AAPL", 50)
executeTrades.sell("AAPL", 50)




