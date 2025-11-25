import pytest
from src.domain.vending_machine import VendingMachine
from src.domain.coin import Coin
from src.domain.product import Product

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

    def test_buy_product_with_exact_funds(self, vending_machine):
        """Test buying a product with exact funds."""
        # Chips cost 0.50
        vending_machine.insert_coin(Coin.QUARTER)
        vending_machine.insert_coin(Coin.QUARTER)
        
        vending_machine.select_product(Product.CHIPS)
        
        assert vending_machine.dispensed_product == Product.CHIPS
        assert vending_machine.current_amount == 0.0
        assert vending_machine.display == "THANK YOU"
        assert vending_machine.display == "INSERT COIN"  # Should reset after reading

    def test_buy_product_insufficient_funds(self, vending_machine):
        """Test trying to buy product without enough money."""
        # Cola costs 1.00
        vending_machine.insert_coin(Coin.QUARTER)
        
        vending_machine.select_product(Product.COLA)
        
        assert vending_machine.dispensed_product is None
        assert vending_machine.current_amount == 0.25
        assert vending_machine.display == "PRICE $1.00"
        assert vending_machine.display == "$0.25"  # Should return to current amount

    def test_buy_product_without_money(self, vending_machine):
        """Test trying to buy product with 0 money."""
        vending_machine.select_product(Product.CANDY)
        
        assert vending_machine.dispensed_product is None
        assert vending_machine.display == "PRICE $0.65"
        assert vending_machine.display == "INSERT COIN"

    def test_buy_product_with_change(self, vending_machine):
        """Test buying product with change returned."""
        # Candy costs 0.65. Insert 0.75 (3 quarters)
        vending_machine.insert_coin(Coin.QUARTER)
        vending_machine.insert_coin(Coin.QUARTER)
        vending_machine.insert_coin(Coin.QUARTER)
        
        vending_machine.select_product(Product.CANDY)
        
        assert vending_machine.dispensed_product == Product.CANDY
        assert vending_machine.current_amount == 0.0
        assert vending_machine.display == "THANK YOU"
        # Change should be 0.10 (Dime)
        assert vending_machine.coin_return == [Coin.DIME]

    def test_buy_product_with_complex_change(self, vending_machine):
        """Test buying product with complex change returned."""
        # Chips costs 0.50. Insert 0.65 (2 quarters, 1 dime, 1 nickel)
        vending_machine.insert_coin(Coin.QUARTER)
        vending_machine.insert_coin(Coin.QUARTER)
        vending_machine.insert_coin(Coin.DIME)
        vending_machine.insert_coin(Coin.NICKEL)
        
        vending_machine.select_product(Product.CHIPS)
        
        assert vending_machine.dispensed_product == Product.CHIPS
        assert vending_machine.current_amount == 0.0
        # Change should be 0.15 (Dime + Nickel)
        # Note: Order depends on greedy implementation, usually largest first
        assert len(vending_machine.coin_return) == 2
        assert Coin.DIME in vending_machine.coin_return
        assert Coin.NICKEL in vending_machine.coin_return

    def test_return_coins(self, vending_machine):
        """Test returning coins before purchase."""
        vending_machine.insert_coin(Coin.QUARTER)
        vending_machine.insert_coin(Coin.DIME)
        
        vending_machine.return_coins()
        
        assert vending_machine.current_amount == 0.0
        assert vending_machine.display == "INSERT COIN"
        assert len(vending_machine.coin_return) == 2
        assert Coin.QUARTER in vending_machine.coin_return
        assert Coin.DIME in vending_machine.coin_return

    def test_return_coins_empty(self, vending_machine):
        """Test returning coins when no money inserted."""
        vending_machine.return_coins()
        
        assert vending_machine.current_amount == 0.0
        assert vending_machine.coin_return == []

    def test_return_coins_with_rejected_coins(self, vending_machine):
        """Test returning coins when return bin already has rejected coins."""
        vending_machine.insert_coin(Coin.PENNY) # Goes to return immediately
        vending_machine.insert_coin(Coin.QUARTER) # Goes to amount
        
        vending_machine.return_coins()
        
        assert vending_machine.current_amount == 0.0
        assert len(vending_machine.coin_return) == 2
        assert Coin.PENNY in vending_machine.coin_return
        assert Coin.QUARTER in vending_machine.coin_return

    def test_sold_out_display(self):
        """Test selecting a sold out product."""
        inventory = {Product.COLA: 0, Product.CHIPS: 5, Product.CANDY: 5}
        vm = VendingMachine(inventory=inventory)
        
        vm.select_product(Product.COLA)
        
        assert vm.display == "SOLD OUT"
        assert vm.display == "INSERT COIN"

    def test_sold_out_preserves_amount(self):
        """Test selecting a sold out product with money inserted."""
        inventory = {Product.COLA: 0, Product.CHIPS: 5, Product.CANDY: 5}
        vm = VendingMachine(inventory=inventory)
        
        vm.insert_coin(Coin.QUARTER) # 0.25
        
        vm.select_product(Product.COLA)
        
        assert vm.display == "SOLD OUT"
        assert vm.display == "$0.25"
        assert vm.current_amount == 0.25

    def test_purchase_decrements_inventory(self):
        """Test that a successful purchase reduces inventory."""
        vm = VendingMachine() # Default inventory is 5
        vm.insert_coin(Coin.QUARTER)
        vm.insert_coin(Coin.QUARTER)
        
        vm.select_product(Product.CHIPS) # 0.50
        
        assert vm.dispensed_product == Product.CHIPS
        assert vm.inventory[Product.CHIPS] == 4

    def test_inventory_initialization(self):
        """Test custom inventory initialization."""
        inventory = {Product.COLA: 10, Product.CHIPS: 0, Product.CANDY: 1}
        vm = VendingMachine(inventory=inventory)
        
        assert vm.inventory[Product.COLA] == 10
        assert vm.inventory[Product.CHIPS] == 0
        assert vm.inventory[Product.CANDY] == 1
