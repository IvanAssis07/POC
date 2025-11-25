from src.domain.vending_machine import VendingMachine

def test_initial_inventory():
    """US5.3 - Criterion 1: Machine starts with default inventory"""
    vm = VendingMachine()
    
    # Should have default inventory (e.g., 5 of each product)
    assert vm.get_inventory("cola") == 5
    assert vm.get_inventory("chips") == 5
    assert vm.get_inventory("candy") == 5

def test_sold_out_message():
    """US5.1 - Criterion 1: Display SOLD OUT when product is out of stock"""
    vm = VendingMachine()
    
    # Set cola inventory to 0
    vm.inventory["cola"] = 0
    
    # Insert sufficient funds
    for _ in range(4):
        vm.insert_coin("quarter")  # $1.00
    
    # Try to select cola
    vm.select_product("cola")
    
    # Should display SOLD OUT
    assert vm.display == "SOLD OUT"

def test_sold_out_no_deduction():
    """US5.2 - Criterion 2: SOLD OUT doesn't deduct money"""
    vm = VendingMachine()
    
    # Set chips inventory to 0
    vm.inventory["chips"] = 0
    
    # Insert money
    vm.insert_coin("quarter")
    vm.insert_coin("quarter")  # $0.50
    
    # Try to select chips
    vm.select_product("chips")
    
    # Should display SOLD OUT
    assert vm.display == "SOLD OUT"
    
    # Balance should NOT be deducted
    assert round(vm.balance, 2) == 0.50
    
    # Display should return to balance after SOLD OUT message
    assert vm.display == "$0.50"


def test_inventory_decrements():
    """US5.3 - Criterion 3: Inventory decrements after sale"""
    vm = VendingMachine()
    
    # Check initial inventory
    assert vm.get_inventory("candy") == 5
    
    # Insert money and buy candy
    vm.insert_coin("quarter")
    vm.insert_coin("quarter")
    vm.insert_coin("dime")
    vm.insert_coin("nickel")  # $0.65
    
    vm.select_product("candy")
    
    # Should be successful
    assert vm.display == "THANK YOU"
    
    # Inventory should decrease by 1
    assert vm.get_inventory("candy") == 4



