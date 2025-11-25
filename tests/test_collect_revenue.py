from src.domain.vending_machine import VendingMachine

def test_collect_revenue_accumulated():
    vm = VendingMachine()
    # Sell Cola ($1.00)
    vm.insert_coin("quarter")
    vm.insert_coin("quarter")
    vm.insert_coin("quarter")
    vm.insert_coin("quarter")
    vm.select_product("cola")
    
    # Sell Chips ($0.50)
    vm.insert_coin("quarter")
    vm.insert_coin("quarter")
    vm.select_product("chips")
    
    # Total revenue should be 1.50
    message = vm.service_collect()
    assert message == "COLLECTED $1.50"
    
    # Verify revenue is zeroed
    message = vm.service_collect()
    assert message == "COLLECTED $0.00"

def test_collect_does_not_affect_change_bank_or_transaction():
    vm = VendingMachine()
    # Add revenue
    vm.insert_coin("quarter")
    vm.insert_coin("quarter")
    vm.insert_coin("quarter")
    vm.insert_coin("quarter")
    vm.select_product("cola") # Revenue $1.00
    
    # Start new transaction
    vm.insert_coin("quarter") # Balance $0.25
    
    # Check change bank before collect
    # Assuming default bank (10 each) + 4 quarters from sale + 1 quarter from current
    initial_quarters = vm.change_bank["quarter"]
    assert initial_quarters == 15
    
    # Collect revenue
    message = vm.service_collect()
    assert message == "COLLECTED $1.00"
    
    # Verify change bank is untouched
    assert vm.change_bank["quarter"] == initial_quarters
    
    # Verify current transaction is untouched
    assert vm.display == "$0.25"

def test_collect_revenue_exact_change_interaction():
    vm = VendingMachine()
    # Empty change bank to force EXACT CHANGE ONLY
    vm.change_bank = {"quarter": 0, "dime": 0, "nickel": 0}
    
    assert vm.display == "EXACT CHANGE ONLY"
    
    # Add some revenue (without adding to change bank via insert_coin, 
    # or assuming insert_coin adds to change bank but we want to test collection)
    # If we use insert_coin, it adds to change bank, so we might exit Exact Change mode.
    # So let's manually set revenue or use insert_coin and then empty change bank again?
    # Better: Manually set revenue to simulate sales that happened
    vm.revenue = 5.00
    
    # Collect revenue
    message = vm.service_collect()
    assert message == "COLLECTED $5.00"
    
    # Verify still EXACT CHANGE ONLY
    assert vm.display == "EXACT CHANGE ONLY"
    
    # Now verify normal case
    vm.change_bank = {"quarter": 10, "dime": 10, "nickel": 10}
    assert vm.display == "INSERT COIN"
    
    vm.revenue = 2.00
    vm.service_collect()
    
    assert vm.display == "INSERT COIN"
