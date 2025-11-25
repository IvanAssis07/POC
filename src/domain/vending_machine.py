from typing import Optional
from .coin import Coin
from .product import Product

class VendingMachine:
    def __init__(self):
        self.balance = 0.0
        self.coin_return = []
        self._display_message: Optional[str] = None
        self.revenue = 0.0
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
        # Initialize prices from Product enum
        self.prices = {
            "cola": Product.COLA.value,
            "chips": Product.CHIPS.value,
            "candy": Product.CANDY.value
        }

    def get_inventory(self, product_name: str) -> int:
        """Get current inventory for a product."""
        return self.inventory.get(product_name.lower(), 0)

    def can_make_change(self) -> bool:
        """Return True only if the machine can provide change for any product."""
        has_dime = self.change_bank.get("dime", 0) > 0
        has_nickel = self.change_bank.get("nickel", 0) > 0
        return has_dime or has_nickel

    def insert_coin(self, coin_name: str):
        self._display_message = None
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
            price = self.prices.get(product_name.lower(), product.value)
            
            # Check inventory first
            if self.get_inventory(product_name) == 0:
                self._display_message = "SOLD OUT"
                return
            # Calculate potential change
            if self.balance >= price:
                change_amount = self.balance - price
                # If change is needed but cannot be made, show EXACT CHANGE ONLY
                if change_amount > 0 and not self.can_make_change():
                    self._display_message = "EXACT CHANGE ONLY"
                    return
                # Proceed with sale
                self.revenue += price
                self.balance = 0.0
                self._display_message = "THANK YOU"
                # Decrement inventory
                self.inventory[product_name.lower()] -= 1
                # Return change if any
                if change_amount > 0:
                    self._make_change(change_amount)
            else:
                self._display_message = f"PRICE ${price:.2f}"
        except KeyError:
            pass

    def _make_change(self, amount: float):
        """Return change using greedy algorithm (fewest coins) pulling from the change bank."""
        cents = round(amount * 100)
        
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

    def service_price(self, product_name: str, new_price: float) -> str:
        try:
            product = Product[product_name.upper()]
            if new_price <= 0:
                return "INVALID PRICE"
            
            self.prices[product_name.lower()] = new_price
            return f"PRICE UPDATED: {product.name} ${new_price:.2f}"
        except KeyError:
            return "INVALID PRODUCT"

    def service_collect(self) -> str:
        amount = self.revenue
        self.revenue = 0.0
        return f"COLLECTED ${amount:.2f}"

    def return_coins(self):
        """Return all inserted coins to the customer."""
        if self.balance > 0:
            self.coin_return.append(self.balance)
            self.balance = 0.0

    @property
    def display(self) -> str:
        if self._display_message:
            msg = self._display_message
            self._display_message = None
            return msg

        if self.balance == 0:
            if not self.can_make_change():
                return "EXACT CHANGE ONLY"
            return "INSERT COIN"
        return f"${self.balance:.2f}"
