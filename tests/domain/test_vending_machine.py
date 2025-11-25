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

    def test_exact_change_only_display(self):
        """Test display shows EXACT CHANGE ONLY when no change is available."""
        # No Nickels or Dimes
        bank = {Coin.QUARTER: 10, Coin.DIME: 0, Coin.NICKEL: 0, Coin.PENNY: 0}
        vm = VendingMachine(bank=bank)
        
        assert vm.display == "EXACT CHANGE ONLY"

    def test_insert_coin_clears_exact_change_message(self):
        """Test that inserting a coin shows the amount instead of EXACT CHANGE ONLY."""
        bank = {Coin.QUARTER: 10, Coin.DIME: 0, Coin.NICKEL: 0, Coin.PENNY: 0}
        vm = VendingMachine(bank=bank)
        
        vm.insert_coin(Coin.QUARTER)
        
        assert vm.display == "$0.25"

    def test_transaction_updates_bank(self):
        """Test that a transaction adds inserted coins to bank and removes change from bank."""
        # Start with 1 Nickel in bank
        bank = {Coin.QUARTER: 0, Coin.DIME: 0, Coin.NICKEL: 1, Coin.PENNY: 0}
        vm = VendingMachine(bank=bank)
        
        # Insert 3 Quarters (0.75) to buy Candy (0.65)
        # Should return 1 Dime (Wait, bank has no Dimes!)
        # Let's adjust scenario to use available change
        
        # Scenario: Buy Chips (0.50) with 2 Quarters. No change needed.
        # Bank should gain 2 Quarters.
        vm.insert_coin(Coin.QUARTER)
        vm.insert_coin(Coin.QUARTER)
        
        vm.select_product(Product.CHIPS)
        
        assert vm.bank[Coin.QUARTER] == 2
        
    def test_transaction_consumes_change_from_bank(self):
        """Test that change is removed from bank."""
        # Bank has 2 Nickels
        bank = {Coin.QUARTER: 0, Coin.DIME: 0, Coin.NICKEL: 2, Coin.PENNY: 0}
        vm = VendingMachine(bank=bank)
        
        # Buy Chips (0.50) with 0.55 (2 Q + 1 N) -> Change 0.05 (1 N)
        vm.insert_coin(Coin.QUARTER)
        vm.insert_coin(Coin.QUARTER)
        vm.insert_coin(Coin.NICKEL)
        
        vm.select_product(Product.CHIPS)
        
        # Bank should have gained 2 Q + 1 N (inserted), and lost 1 N (change)
        # Net Nickel change: +1 -1 = 0 change in count? No.
        # Initial: 2N. Inserted: 1N. Total before change: 3N. Returned: 1N. Final: 2N.
        # Let's verify Quarters: Initial 0. Final 2.
        
        assert vm.bank[Coin.QUARTER] == 2
        assert vm.bank[Coin.NICKEL] == 2
        assert vm.coin_return == [Coin.NICKEL]

    def test_restock_increments_inventory(self):
        """Test restocking a product increments its inventory."""
        inventory = {Product.COLA: 0, Product.CHIPS: 0, Product.CANDY: 0}
        vm = VendingMachine(inventory=inventory)
        
        vm.restock_product(Product.COLA)
        
        assert vm.inventory[Product.COLA] == 5
        assert vm.display == "RESTOCKED COLA"

    def test_restock_preserves_balance(self):
        """Test restocking does not affect inserted money."""
        vm = VendingMachine()
        vm.insert_coin(Coin.QUARTER)
        
        vm.restock_product(Product.CHIPS)
        
        assert vm.current_amount == 0.25
        assert vm.display == "RESTOCKED CHIPS"
        assert vm.display == "$0.25" # Should return to balance display

    def test_collect_revenue_empty(self):
        """Test collecting revenue when no sales occurred."""
        vm = VendingMachine()
        
        amount = vm.collect_revenue()
        
        assert amount == 0.0
        assert vm.display == "COLLECTED $0.00"

    def test_collect_revenue_accumulates(self):
        """Test that sales accumulate revenue."""
        vm = VendingMachine()
        
        # Buy Cola (1.00)
        vm.insert_coin(Coin.QUARTER)
        vm.insert_coin(Coin.QUARTER)
        vm.insert_coin(Coin.QUARTER)
        vm.insert_coin(Coin.QUARTER)
        vm.select_product(Product.COLA)
        
        # Buy Chips (0.50)
        vm.insert_coin(Coin.QUARTER)
        vm.insert_coin(Coin.QUARTER)
        vm.select_product(Product.CHIPS)
        
        assert vm.revenue == 1.50
        
        collected = vm.collect_revenue()
        
        assert collected == 1.50
        assert vm.revenue == 0.0
        assert vm.display == "COLLECTED $1.50"

    def test_update_price(self):
        """Test updating a product price."""
        vm = VendingMachine()
        
        vm.update_price(Product.COLA, 1.25)
        
        assert vm.prices[Product.COLA] == 1.25
        assert vm.display == "PRICE UPDATED: COLA $1.25"

    def test_update_price_affects_purchase(self):
        """Test that purchase logic uses the new price."""
        vm = VendingMachine()
        vm.update_price(Product.COLA, 1.25)
        
        # Insert old price (1.00)
        vm.insert_coin(Coin.QUARTER)
        vm.insert_coin(Coin.QUARTER)
        vm.insert_coin(Coin.QUARTER)
        vm.insert_coin(Coin.QUARTER)
        
        vm.select_product(Product.COLA)
        
        assert vm.display == "PRICE $1.25"
        assert vm.dispensed_product is None
        
        # Insert extra 0.25
        vm.insert_coin(Coin.QUARTER)
        vm.select_product(Product.COLA)
        
        assert vm.display == "THANK YOU"
        assert vm.dispensed_product == Product.COLA

    def test_update_price_invalid(self):
        """Test that invalid prices are rejected."""
        vm = VendingMachine()
        original_price = vm.prices[Product.CHIPS]
        
        vm.update_price(Product.CHIPS, -0.50)
        
        assert vm.prices[Product.CHIPS] == original_price
        assert vm.display == "INVALID PRICE"
