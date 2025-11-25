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
        # Initialize change bank with reasonable starting coins
        self.change_bank = {
            "quarter": 10,
            "dime": 10,
            "nickel": 10
        }

    def get_inventory(self, product_name: str) -> int:
        """Get current inventory for a product."""
        return self.inventory.get(product_name.lower(), 0)

    def can_make_change(self) -> bool:
        """Return True only if the machine can provide change for any product.
        Simplified rule: if we have at least one dime or nickel, we assume we can make change.
        If both dimes and nickels are zero, we cannot make change for amounts that are not a multiple of 0.25.
        """
        has_dime = self.change_bank.get("dime", 0) > 0
        has_nickel = self.change_bank.get("nickel", 0) > 0
        # If we have any non‑quarter coin, we consider change possible.
        return has_dime or has_nickel


    def insert_coin(self, coin_name: str):
        try:
            # Map string to Enum (case-insensitive)
            coin = Coin[coin_name.upper()]
            self.balance += coin.value
            # Add inserted coin to change bank
            coin_key = coin.name.lower()
            if coin_key in self.change_bank:
                self.change_bank[coin_key] += 1
            else:
                self.change_bank[coin_key] = 1
        except KeyError:
            self.coin_return.append(coin_name)

    def select_product(self, product_name: str):
        try:
            product = Product[product_name.upper()]
            # Check inventory first
            if self.get_inventory(product_name) == 0:
                self._display_message = "SOLD OUT"
                return
            # Calculate potential change
            if self.balance >= product.value:
                change_amount = self.balance - product.value
                # If change is needed but cannot be made, show EXACT CHANGE ONLY
                if change_amount > 0 and not self.can_make_change():
                    self._display_message = "EXACT CHANGE ONLY"
                    return
                # Proceed with sale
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
        """Return change using greedy algorithm (fewest coins) pulling from the change bank."""
        # Convert to cents to avoid floating point issues
        cents = round(amount * 100)
        
        # Coins in descending order (greedy algorithm)
        # Only valid coins: QUARTER, DIME, NICKEL
        coins = [
            (Coin.QUARTER, 25, "quarter"),
            (Coin.DIME, 10, "dime"),
            (Coin.NICKEL, 5, "nickel")
        ]
        
        for coin_enum, coin_cents, coin_key in coins:
            while cents >= coin_cents and self.change_bank.get(coin_key, 0) > 0:
                self.coin_return.append(coin_key)
                self.change_bank[coin_key] -= 1
                cents -= coin_cents
        # If any cents remain (should not happen with given denominations), ignore for now

    def service_restock(self, product_name: str) -> str:
        try:
            product = Product[product_name.upper()]
            key = product_name.lower()
            if key in self.inventory:
                self.inventory[key] += 5
                return f"RESTOCKED {product.name}"
            return "INVALID PRODUCT"
        except KeyError:
            return "INVALID PRODUCT"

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
            # Check if we can make change
            if not self.can_make_change():
                return "EXACT CHANGE ONLY"
            return "INSERT COIN"
        return f"${self.balance:.2f}"
