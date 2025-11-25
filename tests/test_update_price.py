from src.domain.vending_machine import VendingMachine

def test_update_product_price_success():
    vm = VendingMachine()
    
    # Update Cola price to $1.25
    message = vm.service_price("cola", 1.25)
    
    assert message == "PRICE UPDATED: COLA $1.25"
    
    # Verify new price requires more money
    vm.insert_coin("quarter")
    vm.insert_coin("quarter")
    vm.insert_coin("quarter")
    vm.insert_coin("quarter") # $1.00
    
    vm.select_product("cola")
    assert vm.display == "PRICE $1.25"
    
    # Add more money and buy
    vm.insert_coin("quarter") # $1.25
    vm.select_product("cola")
    assert vm.display == "THANK YOU"
    assert vm.balance == 0.0

def test_update_price_invalid_product():
    vm = VendingMachine()
    message = vm.service_price("invalid", 1.00)
    assert message == "INVALID PRODUCT"

def test_update_price_invalid_amount():
    vm = VendingMachine()
    message = vm.service_price("cola", -0.50)
    assert message == "INVALID PRICE"
    
    message = vm.service_price("cola", 0.0)
    assert message == "INVALID PRICE"

def test_update_price_immediate_effect():
    vm = VendingMachine()
    
    # Insert $1.00 (enough for old price)
    vm.insert_coin("quarter")
    vm.insert_coin("quarter")
    vm.insert_coin("quarter")
    vm.insert_coin("quarter")
    
    # Update price to $1.50
    vm.service_price("cola", 1.50)
    
    # Try to buy with old amount
    vm.select_product("cola")
    assert vm.display == "PRICE $1.50"
    
    # Add more money
    vm.insert_coin("quarter")
    vm.insert_coin("quarter") # $1.50
    
    vm.select_product("cola")
    assert vm.display == "THANK YOU"
