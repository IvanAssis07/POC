from src.domain.vending_machine import VendingMachine

def test_restock_cola():
    vm = VendingMachine()
    initial_stock = vm.get_inventory("cola")
    
    message = vm.service_restock("cola")
    
    assert message == "RESTOCKED COLA"
    assert vm.get_inventory("cola") == initial_stock + 5

def test_restock_invalid_product():
    vm = VendingMachine()
    message = vm.service_restock("invalid")
    assert message == "INVALID PRODUCT"

def test_restock_during_transaction():
    vm = VendingMachine()
    vm.insert_coin("quarter")
    initial_balance = vm.balance
    
    vm.service_restock("cola")
    
    assert vm.balance == initial_balance
    assert vm.display == "$0.25"

def test_restock_sold_out_item():
    vm = VendingMachine()
    # Empty stock manually for test setup
    vm.inventory["cola"] = 0
    
    # Verify Sold Out
    vm.insert_coin("quarter")
    vm.insert_coin("quarter")
    vm.insert_coin("quarter")
    vm.insert_coin("quarter") # $1.00
    vm.select_product("cola")
    assert vm.display == "SOLD OUT"
    
    # Restock
    vm.service_restock("cola")
    
    # Try to buy again (balance should be intact per US7.3)
    # Wait, select_product doesn't consume balance if Sold Out.
    assert vm.balance == 1.00
    
    vm.select_product("cola")
    assert vm.display == "THANK YOU"
    assert vm.balance == 0.0
