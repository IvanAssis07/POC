from src.domain.vending_machine import VendingMachine

def test_return_coins_with_balance():
    """US4.1 - Criterion 1: Return all inserted coins"""
    vm = VendingMachine()
    # Insert some coins
    vm.insert_coin("quarter")
    vm.insert_coin("dime")
    vm.insert_coin("nickel")  # Total: $0.40
    
    # Verify balance before return (use round to avoid floating point issues)
    assert round(vm.balance, 2) == 0.40
    
    # Return coins
    vm.return_coins()
    
    # Balance should be zero
    assert vm.balance == 0.0
    # Coins should be in coin_return (as single value representing total)
    assert round(vm.coin_return[0], 2) == 0.40

def test_return_coins_display():
    """US4.1 - Criterion 3: Display shows INSERT COIN after return"""
    vm = VendingMachine()
    # Insert coins
    vm.insert_coin("quarter")
    vm.insert_coin("quarter")
    
    # Verify balance is shown
    assert vm.display == "$0.50"
    
    # Return coins
    vm.return_coins()
    
    # Display should show INSERT COIN
    assert vm.display == "INSERT COIN"

def test_return_coins_no_balance():
    """US4.1 - Criterion 4: No effect when no coins inserted"""
    vm = VendingMachine()
    
    # No coins inserted
    assert vm.balance == 0.0
    assert vm.display == "INSERT COIN"
    
    # Return coins (should do nothing)
    vm.return_coins()
    
    # Should remain the same
    assert vm.balance == 0.0
    assert vm.display == "INSERT COIN"
    assert vm.coin_return == []


def test_return_coins_after_price_message():
    """US4.2 - Criterion 1: Return coins after seeing PRICE message"""
    vm = VendingMachine()
    
    # Insert insufficient funds
    vm.insert_coin("quarter")  # $0.25
    
    # Try to buy cola ($1.00)
    vm.select_product("cola")
    
    # Should show PRICE
    assert vm.display == "PRICE $1.00"
    
    # Balance should still be there
    assert round(vm.balance, 2) == 0.25
    
    # Return coins
    vm.return_coins()
    
    # Balance should be zero
    assert vm.balance == 0.0
    # Display should show INSERT COIN
    assert vm.display == "INSERT COIN"
    # Coins should be in return
    assert round(vm.coin_return[0], 2) == 0.25



