from src.domain.vending_machine import VendingMachine

def test_exact_change_only_display():
    """US6.1 - Criterion 1: Display EXACT CHANGE ONLY when can't make change"""
    vm = VendingMachine()
    
    # Empty the change bank
    vm.change_bank = {"quarter": 0, "dime": 0, "nickel": 0}
    
    # Display should show EXACT CHANGE ONLY instead of INSERT COIN
    assert vm.display == "EXACT CHANGE ONLY"

def test_exact_change_display_when_change_available():
    """US6.2 - Criterion 1: Display INSERT COIN when change can be made"""
    vm = VendingMachine()
    # Ensure change bank has coins (default already has)
    vm.change_bank = {"quarter": 5, "dime": 5, "nickel": 5}
    assert vm.display == "INSERT COIN"


def test_exact_change_after_depleting_change_bank():
    """US6.2 - Criterion 2: After depleting change bank, display switches to EXACT CHANGE ONLY"""
    vm = VendingMachine()
    # Set change bank to have only enough for one transaction
    vm.change_bank = {"quarter": 1, "dime": 0, "nickel": 0}
    # Insert $1.00 for cola (price $1.00) -> no change needed, balance zero
    for _ in range(4):
        vm.insert_coin("quarter")
    vm.select_product("cola")
    # Now try to buy candy ($0.65) with $1.00, requiring $0.35 change which we cannot make
    for _ in range(4):
        vm.insert_coin("quarter")
    vm.select_product("candy")
    # Since we cannot make exact change, display should be EXACT CHANGE ONLY
    assert vm.display == "EXACT CHANGE ONLY"
