from typing import Optional
from .coin import Coin
from .product import Product

class VendingMachine:
    def __init__(self):
        self.balance = 0.0
        self.coin_return = []
        self._display_message: Optional[str] = None
        # Initialize inventory with default stock (5 units each)
        self.inventory = {
            "cola": 5,
            "chips": 5,
            "candy": 5
        }

    def get_inventory(self, product_name: str) -> int:
        """Get current inventory for a product."""
        return self.inventory.get(product_name.lower(), 0)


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
            
            # Check if product is in stock
            if self.get_inventory(product_name) == 0:
                self._display_message = "SOLD OUT"
                return
            
            if self.balance >= product.value:
                change_amount = self.balance - product.value
                self.balance = 0.0
                self._display_message = "THANK YOU"
                
                # Decrement inventory
                self.inventory[product_name.lower()] -= 1
                
                # Return change if any
                if change_amount > 0:
                    self._make_change(change_amount)
            else:
                self._display_message = f"PRICE ${product.value:.2f}"
        except KeyError:
            pass


    def _make_change(self, amount: float):
        """Return change using greedy algorithm (fewest coins)."""
        # Convert to cents to avoid floating point issues
        cents = round(amount * 100)
        
        # Coins in descending order (greedy algorithm)
        # Only valid coins: QUARTER, DIME, NICKEL
        coins = [
            (Coin.QUARTER, 25),
            (Coin.DIME, 10),
            (Coin.NICKEL, 5)
        ]
        
        for coin_enum, coin_cents in coins:
            while cents >= coin_cents:
                self.coin_return.append(coin_enum.name.lower())
                cents -= coin_cents

    def return_coins(self):
        """Return all inserted coins to the customer."""
        if self.balance > 0:
            # Add balance amount to coin_return
            self.coin_return.append(self.balance)
            self.balance = 0.0


    @property
    def display(self) -> str:
        if self._display_message:
            msg = self._display_message
            self._display_message = None
            return msg

        if self.balance == 0:
            return "INSERT COIN"
        return f"${self.balance:.2f}"
