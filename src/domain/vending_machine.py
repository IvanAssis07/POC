from typing import List, Optional, Dict
from .coin import Coin
from .product import Product

class VendingMachine:
    """
    Vending Machine that accepts coins and manages product selection.
    """

    def __init__(self, inventory: Dict[Product, int] = None, bank: Dict[Coin, int] = None):
        self._inserted_coins: List[Coin] = []
        self._coin_return: List[Coin] = []
        self._display_message: Optional[str] = None
        self._dispensed_product: Optional[Product] = None
        
        # Default inventory: 5 of each
        if inventory is None:
            self._inventory = {p: 5 for p in Product}
        else:
            self._inventory = inventory
            
        # Default bank: 10 of each coin for change
        if bank is None:
            self._bank = {c: 10 for c in Coin}
        else:
            self._bank = bank
            
        # Initialize prices from Product enum defaults
        self._prices = {p: p.value for p in Product}
            
        self._revenue = 0.0

    @property
    def current_amount(self) -> float:
        """Returns the current amount of money inserted."""
        return sum(c.value for c in self._inserted_coins)

    @property
    def coin_return(self) -> List[Coin]:
        """Returns the list of rejected coins in the return bin."""
        return self._coin_return

    @property
    def dispensed_product(self) -> Optional[Product]:
        """Returns the product currently in the dispenser bin."""
        return self._dispensed_product

    @property
    def inventory(self) -> Dict[Product, int]:
        """Returns the current inventory status."""
        return self._inventory
        
    @property
    def bank(self) -> Dict[Coin, int]:
        """Returns the current coins in the machine bank."""
        return self._bank
        
    @property
    def revenue(self) -> float:
        """Returns the accumulated revenue."""
        return self._revenue
        
    @property
    def prices(self) -> Dict[Product, float]:
        """Returns the current product prices."""
        return self._prices

    @property
    def display(self) -> str:
        """
        Returns the current message on the display.
        Handles temporary messages.
        Checks for Exact Change Only condition.
        """
        if self._display_message:
            message = self._display_message
            self._display_message = None
            return message

        if self.current_amount == 0:
            # Check if we can make change (heuristic: need nickels and dimes)
            if self._bank.get(Coin.NICKEL, 0) == 0 and self._bank.get(Coin.DIME, 0) == 0:
                return "EXACT CHANGE ONLY"
            return "INSERT COIN"
            
        return f"${self.current_amount:.2f}"

    def insert_coin(self, coin: Coin) -> None:
        """
        Accepts a coin.
        Valid coins are stored in inserted_coins.
        Invalid coins (Penny) are sent to coin_return.
        """
        if coin == Coin.PENNY:
            self._coin_return.append(coin)
        else:
            self._inserted_coins.append(coin)

    def select_product(self, product: Product) -> None:
        """
        Attempts to purchase a selected product.
        """
        if self._inventory.get(product, 0) == 0:
            self._display_message = "SOLD OUT"
            return

        amount = self.current_amount
        price = self._prices[product]
        
        if amount >= price:
            self._dispensed_product = product
            self._inventory[product] -= 1
            self._revenue += price # Track revenue
            
            # Move inserted coins to bank
            for coin in self._inserted_coins:
                self._bank[coin] = self._bank.get(coin, 0) + 1
            self._inserted_coins = [] # Clear inserted
            
            change_amount = amount - price
            if change_amount > 0:
                self._return_change(change_amount)
            
            self._display_message = "THANK YOU"
        else:
            self._display_message = f"PRICE ${price:.2f}"

    def _return_change(self, amount: float) -> None:
        """
        Calculates and places change in the coin return.
        Removes coins from bank.
        """
        cents = int(round(amount * 100))
        
        # Greedy algorithm using available coins in bank
        for coin in [Coin.QUARTER, Coin.DIME, Coin.NICKEL, Coin.PENNY]:
            coin_cents = int(round(coin.value * 100))
            while cents >= coin_cents and self._bank.get(coin, 0) > 0:
                self._coin_return.append(coin)
                self._bank[coin] -= 1
                cents -= coin_cents

    def return_coins(self) -> None:
        """
        Returns the currently inserted amount to the coin return.
        """
        # Just move inserted coins to return
        self._coin_return.extend(self._inserted_coins)
        self._inserted_coins = []

    def restock_product(self, product: Product) -> None:
        """
        Increments the inventory of a specific product by 5 units.
        Updates display to confirm restocking.
        Does not affect current transaction balance.
        """
        self._inventory[product] += 5
        self._display_message = f"RESTOCKED {product.name}"

    def collect_revenue(self) -> float:
        """
        Collects the accumulated revenue.
        Resets revenue counter to 0.
        Updates display with collected amount.
        Returns the collected amount.
        """
        collected = self._revenue
        self._revenue = 0.0
        self._display_message = f"COLLECTED ${collected:.2f}"
        return collected

    def update_price(self, product: Product, new_price: float) -> None:
        """
        Updates the price of a product.
        Validates that price is positive.
        Updates display with confirmation.
        """
        if new_price <= 0:
            self._display_message = "INVALID PRICE"
            return
            
        self._prices[product] = new_price
        self._display_message = f"PRICE UPDATED: {product.name} ${new_price:.2f}"
