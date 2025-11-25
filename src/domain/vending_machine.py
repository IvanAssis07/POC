from typing import List, Optional, Dict
from .coin import Coin
from .product import Product

class VendingMachine:
    """
    Vending Machine that accepts coins and manages product selection.
    """

    def __init__(self, inventory: Dict[Product, int] = None):
        self._current_amount = 0.0
        self._coin_return: List[Coin] = []
        self._display_message: Optional[str] = None
        self._dispensed_product: Optional[Product] = None
        # Default inventory: 5 of each if not specified
        if inventory is None:
            self._inventory = {p: 5 for p in Product}
        else:
            self._inventory = inventory

    @property
    def current_amount(self) -> float:
        """Returns the current amount of money inserted."""
        return self._current_amount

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
    def display(self) -> str:
        """
        Returns the current message on the display.
        Handles temporary messages (THANK YOU, PRICE, SOLD OUT) which are cleared after reading.
        """
        if self._display_message:
            message = self._display_message
            self._display_message = None  # Clear message after reading (one-time view)
            return message

        if self._current_amount == 0:
            return "INSERT COIN"
        return f"${self._current_amount:.2f}"

    def insert_coin(self, coin: Coin) -> None:
        """
        Accepts a coin.
        Valid coins (Nickel, Dime, Quarter) increase the current amount.
        Invalid coins (Penny) are sent to the coin return.
        """
        if coin == Coin.PENNY:
            self._coin_return.append(coin)
        else:
            self._current_amount += coin.value

    def select_product(self, product: Product) -> None:
        """
        Attempts to purchase a selected product.
        Checks inventory first.
        If sold out: Shows SOLD OUT.
        If sufficient funds: Dispenses product, returns change, shows THANK YOU, resets amount.
        If insufficient funds: Shows PRICE <value>.
        """
        if self._inventory.get(product, 0) == 0:
            self._display_message = "SOLD OUT"
            return

        if self._current_amount >= product.value:
            self._dispensed_product = product
            self._inventory[product] -= 1  # Decrement stock
            
            change_amount = self._current_amount - product.value
            if change_amount > 0:
                self._return_change(change_amount)
            
            self._current_amount = 0.0
            self._display_message = "THANK YOU"
        else:
            self._display_message = f"PRICE ${product.value:.2f}"

    def _return_change(self, amount: float) -> None:
        """
        Calculates and places change in the coin return.
        Uses a greedy algorithm to minimize number of coins.
        """
        # Convert to cents to avoid floating point issues
        cents = int(round(amount * 100))
        
        for coin in [Coin.QUARTER, Coin.DIME, Coin.NICKEL, Coin.PENNY]:
            coin_cents = int(round(coin.value * 100))
            while cents >= coin_cents:
                self._coin_return.append(coin)
                cents -= coin_cents

    def return_coins(self) -> None:
        """
        Returns the currently inserted amount to the coin return.
        Resets the current amount to 0.
        """
        if self._current_amount > 0:
            self._return_change(self._current_amount)
            self._current_amount = 0.0
