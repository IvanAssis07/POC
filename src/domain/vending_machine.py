from typing import Optional
from .coin import Coin
from .product import Product

class VendingMachine:
    def __init__(self):
        self.balance = 0.0
        self.coin_return = []
        self._display_message: Optional[str] = None

    def insert_coin(self, coin_name: str):
        try:
            # Map string to Enum (case-insensitive)
            coin = Coin[coin_name.upper()]
            self.balance += coin.value
        except KeyError:
            self.coin_return.append(coin_name)

    def select_product(self, product_name: str):
        try:
            product = Product[product_name.upper()]
            if self.balance >= product.value:
                self.balance -= product.value
                self._display_message = "THANK YOU"
            else:
                self._display_message = f"PRICE ${product.value:.2f}"
        except KeyError:
            pass

    @property
    def display(self) -> str:
        if self._display_message:
            msg = self._display_message
            self._display_message = None
            return msg

        if self.balance == 0:
            return "INSERT COIN"
        return f"${self.balance:.2f}"
