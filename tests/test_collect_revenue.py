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
    assert vm.balance == 0.25
    assert vm.display == "$0.25"
