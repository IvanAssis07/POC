from typing import List
from .coin import Coin

class VendingMachine:
    """
    Vending Machine that accepts coins and manages product selection.
    """

    def __init__(self):
        self._current_amount = 0.0
        self._coin_return: List[Coin] = []

    @property
    def current_amount(self) -> float:
        """Returns the current amount of money inserted."""
        return self._current_amount

    @property
    def coin_return(self) -> List[Coin]:
        """Returns the list of rejected coins in the return bin."""
        return self._coin_return

    @property
    def display(self) -> str:
        """
        Returns the current message on the display.
        If no coins are inserted, displays 'INSERT COIN'.
        Otherwise, displays the current amount formatted as currency.
        """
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
