"""
Vending Machine - Conventional Implementation
Domain models for vending machine functionality
"""

from typing import List
from dataclasses import dataclass, field


@dataclass
class VendingMachine:
    """Main vending machine class handling coin insertion and display."""

    balance: float = 0.0
    display: str = "INSERT COIN"
    coin_return: List[str] = field(default_factory=list)

    # Valid coins and their values
    VALID_COINS = {
        "nickel": 0.05,
        "dime": 0.10,
        "quarter": 0.25
    }

    def insert_coin(self, coin_type: str) -> None:
        """Insert a coin into the vending machine."""
        coin_type = coin_type.lower().strip()

        if coin_type in self.VALID_COINS:
            # Valid coin - add to balance
            coin_value = self.VALID_COINS[coin_type]
            self.balance += coin_value

            # Update display
            self.display = f"${self.balance:.2f}"
        else:
            # Invalid coin - reject it
            self.coin_return.append(coin_type)
            # Display remains unchanged

    def get_display(self) -> str:
        """Get current display message."""
        return self.display

    def get_coin_return(self) -> List[str]:
        """Get coins in the coin return."""
        return self.coin_return.copy()

    def clear_coin_return(self) -> List[str]:
        """Clear and return coins from coin return."""
        coins = self.coin_return.copy()
        self.coin_return.clear()
        return coins
