from src.domain.vending_machine import VendingMachine

def test_accept_nickel():
    vm = VendingMachine()
    vm.insert_coin("nickel")
    assert vm.balance == 0.05

def test_accept_dime():
    vm = VendingMachine()
    vm.insert_coin("dime")
    assert vm.balance == 0.10

def test_accept_quarter():
    vm = VendingMachine()
    vm.insert_coin("quarter")
    assert vm.balance == 0.25

def test_reject_penny():
    vm = VendingMachine()
    vm.insert_coin("penny")
    assert vm.balance == 0.0
    assert vm.coin_return == ["penny"]

def test_display_insert_coin():
    vm = VendingMachine()
    assert vm.display == "INSERT COIN"

def test_display_balance():
    vm = VendingMachine()
    vm.insert_coin("nickel")
    assert vm.display == "$0.05"
