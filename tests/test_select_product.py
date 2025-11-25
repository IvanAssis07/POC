from src.domain.vending_machine import VendingMachine

def test_select_cola_sufficient_funds():
    vm = VendingMachine()
    # Insert $1.00
    for _ in range(4):
        vm.insert_coin("quarter")
    
    vm.select_product("cola")
    
    assert vm.display == "THANK YOU"
    assert vm.balance == 0.0
    assert vm.display == "INSERT COIN"

def test_select_chips_sufficient_funds():
    vm = VendingMachine()
    vm.insert_coin("quarter")
    vm.insert_coin("quarter") # $0.50
    
    vm.select_product("chips")
    
    assert vm.display == "THANK YOU"
    assert vm.balance == 0.0
    assert vm.display == "INSERT COIN"

def test_select_candy_sufficient_funds():
    vm = VendingMachine()
    vm.insert_coin("quarter")
    vm.insert_coin("quarter")
    vm.insert_coin("dime")
    vm.insert_coin("nickel") # $0.65
    
    vm.select_product("candy")
    
    assert vm.display == "THANK YOU"
    assert vm.balance == 0.0
    assert vm.display == "INSERT COIN"

def test_select_cola_insufficient_funds():
    vm = VendingMachine()
    vm.insert_coin("quarter") # $0.25
    
    vm.select_product("cola") # Price $1.00
    
    assert vm.display == "PRICE $1.00"
    assert vm.balance == 0.25
    assert vm.display == "$0.25"
