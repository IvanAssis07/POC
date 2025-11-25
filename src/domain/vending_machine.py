from .coin import Coin

class VendingMachine:
    def __init__(self):
        self.balance = 0.0
        self.coin_return = []

    def insert_coin(self, coin_name: str):
        try:
            # Map string to Enum (case-insensitive)
            coin = Coin[coin_name.upper()]
            self.balance += coin.value
        except KeyError:
            self.coin_return.append(coin_name)

    @property
    def display(self) -> str:
        if self.balance == 0:
            return "INSERT COIN"
        return f"${self.balance:.2f}"
