from src.domain.vending_machine import VendingMachine
from src.domain.coin import Coin

def test_make_change_candy():
    vm = VendingMachine()
    # Insert $1.00 (4 quarters)
    for _ in range(4):
        vm.insert_coin("quarter")
        
    vm.select_product("candy") # $0.65
    
    # Expected change: 0.35 -> 1 Quarter (0.25) + 1 Dime (0.10)
    # Checking if coin_return contains the correct coins
    # Note: coin_return currently stores whatever insert_coin rejects (strings).
    # We need to decide if make_change returns strings or Enums.
    # Let's assume strings for consistency with insert_coin input, or Enums if internal.
    # The previous implementation of insert_coin appends coin_name (str) to coin_return on reject.
    # So let's expect strings "quarter", "dime".
    
    assert vm.display == "THANK YOU"
    assert vm.balance == 0.0
    
    expected_change = ["quarter", "dime"]
    # Sort to ignore order for now, although greedy implies specific order
    assert sorted(vm.coin_return) == sorted(expected_change)

def test_make_change_chips():
    vm = VendingMachine()
    # Insert $0.75 (3 quarters)
    for _ in range(3):
        vm.insert_coin("quarter")
        
    vm.select_product("chips") # $0.50
    
    # Expected change: 0.25 -> 1 Quarter
    assert vm.display == "THANK YOU"
    assert vm.balance == 0.0
    
    expected_change = ["quarter"]
    assert sorted(vm.coin_return) == sorted(expected_change)

def test_make_change_cola():
    vm = VendingMachine()
    # Insert $1.25 (5 quarters)
    for _ in range(5):
        vm.insert_coin("quarter")
        
    vm.select_product("cola") # $1.00
    
    # Expected change: 0.25 -> 1 Quarter
    assert vm.display == "THANK YOU"
    assert vm.balance == 0.0
    
    expected_change = ["quarter"]
    assert sorted(vm.coin_return) == sorted(expected_change)

def test_no_change_exact_amount():
    vm = VendingMachine()
    # Insert exactly $0.50 (2 quarters)
    vm.insert_coin("quarter")
    vm.insert_coin("quarter")
        
    vm.select_product("chips") # $0.50
    
    # No change expected
    assert vm.display == "THANK YOU"
    assert vm.balance == 0.0
    assert vm.coin_return == []  # Empty coin return

def test_change_decimal_precision():
    """Test US3.2 - Criterion 4: Precise decimal calculation"""
    vm = VendingMachine()
    # Insert $1.00
    for _ in range(4):
        vm.insert_coin("quarter")
        
    vm.select_product("candy") # $0.65
    
    # Change should be exactly $0.35 (1 quarter + 1 dime)
    # Testing that $1.00 - $0.65 = exactly $0.35
    assert vm.balance == 0.0
    
    # Verify exact change amount (quarter=25¢ + dime=10¢ = 35¢)
    assert "quarter" in vm.coin_return
    assert "dime" in vm.coin_return
    assert len(vm.coin_return) == 2
