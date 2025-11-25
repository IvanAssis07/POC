from enum import Enum

class Coin(Enum):
    """
    Enum representing the different types of coins.
    Each coin has a specific value and physical properties (implied).
    """
    PENNY = 0.01
    NICKEL = 0.05
    DIME = 0.10
    QUARTER = 0.25
