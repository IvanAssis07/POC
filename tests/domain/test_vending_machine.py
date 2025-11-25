import pytest
from src.domain.vending_machine import VendingMachine
from src.domain.coin import Coin

class TestVendingMachineAcceptCoins:
    
    @pytest.fixture
    def vending_machine(self):
        return VendingMachine()

    def test_initial_state(self, vending_machine):
        """Test that initial state is correct (0 amount, empty return, correct display)."""
        assert vending_machine.current_amount == 0.0
        assert vending_machine.coin_return == []
        assert vending_machine.display == "INSERT COIN"

    def test_accept_nickel(self, vending_machine):
        """Test accepting a nickel (0.05)."""
        vending_machine.insert_coin(Coin.NICKEL)
        assert vending_machine.current_amount == 0.05
        assert vending_machine.display == "$0.05"

    def test_accept_dime(self, vending_machine):
        """Test accepting a dime (0.10)."""
        vending_machine.insert_coin(Coin.DIME)
        assert vending_machine.current_amount == 0.10
        assert vending_machine.display == "$0.10"

    def test_accept_quarter(self, vending_machine):
        """Test accepting a quarter (0.25)."""
        vending_machine.insert_coin(Coin.QUARTER)
        assert vending_machine.current_amount == 0.25
        assert vending_machine.display == "$0.25"

    def test_reject_penny(self, vending_machine):
        """Test rejecting a penny (0.01)."""
        vending_machine.insert_coin(Coin.PENNY)
        assert vending_machine.current_amount == 0.0
        assert vending_machine.coin_return == [Coin.PENNY]
        assert vending_machine.display == "INSERT COIN"  # Display shouldn't change

    def test_multiple_coins_accumulation(self, vending_machine):
        """Test inserting multiple coins accumulates value correctly."""
        vending_machine.insert_coin(Coin.NICKEL)
        vending_machine.insert_coin(Coin.QUARTER)
        vending_machine.insert_coin(Coin.DIME)
        
        # 0.05 + 0.25 + 0.10 = 0.40
        assert vending_machine.current_amount == pytest.approx(0.40)
        assert vending_machine.display == "$0.40"

    def test_mixed_valid_and_invalid_coins(self, vending_machine):
        """Test inserting a mix of valid and invalid coins."""
        vending_machine.insert_coin(Coin.NICKEL)
        vending_machine.insert_coin(Coin.PENNY)
        vending_machine.insert_coin(Coin.DIME)
        
        assert vending_machine.current_amount == pytest.approx(0.15)
        assert vending_machine.coin_return == [Coin.PENNY]
        assert vending_machine.display == "$0.15"
