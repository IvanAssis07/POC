import sys
from typing import List
from src.domain.vending_machine import VendingMachine
from src.domain.coin import Coin
from src.domain.product import Product

def main():
    vm = VendingMachine()
    
    # Mapeamentos para parsing
    COIN_MAP = {
        "NICKEL": Coin.NICKEL,
        "DIME": Coin.DIME,
        "QUARTER": Coin.QUARTER,
        "PENNY": Coin.PENNY
    }
    
    PRODUCT_MAP = {
        "COLA": Product.COLA,
        "CHIPS": Product.CHIPS,
        "CANDY": Product.CANDY
    }

    print("Vending Machine CLI v1.0")
    print("Type 'EXIT' to quit.")
    print(f"Display: {vm.display}")

    while True:
        try:
            line = input("> ").strip()
        except EOFError:
            break
            
        if not line:
            continue
            
        parts = line.upper().split()
        command = parts[0]
        
        if command == "EXIT":
            if vm.current_amount > 0:
                vm.return_coins()
                print(f"Returning coins: {vm.coin_return}")
            print("GOODBYE")
            break
            
        elif command == "INSERT":
            if len(parts) < 2:
                print("INVALID COMMAND")
            else:
                coin_name = parts[1]
                if coin_name in COIN_MAP:
                    vm.insert_coin(COIN_MAP[coin_name])
                    # Check for rejected coin immediately
                    if vm.coin_return and vm.coin_return[-1] == Coin.PENNY:
                         print("Coin Rejected: PENNY")
                         # Clear return bin for CLI clarity? 
                         # Ideally user checks return bin, but for CLI we can show it.
                         vm._coin_return = [] 
                else:
                    print("INVALID COIN")
                    
        elif command == "SELECT":
            if len(parts) < 2:
                print("INVALID COMMAND")
            else:
                product_name = parts[1]
                if product_name in PRODUCT_MAP:
                    vm.select_product(PRODUCT_MAP[product_name])
                    if vm.dispensed_product:
                        print(f"Dispensed: {vm.dispensed_product.name}")
                        if vm.coin_return:
                            print(f"Change: {vm.coin_return}")
                            vm._coin_return = [] # Simulate taking change
                else:
                    print("INVALID PRODUCT")
                    
        elif command == "RETURN" and len(parts) > 1 and parts[1] == "COINS":
            vm.return_coins()
            print(f"Returned: {vm.coin_return}")
            vm._coin_return = [] # Simulate taking coins
            
        elif command == "SERVICE":
            if len(parts) < 2:
                print("INVALID COMMAND")
            else:
                subcommand = parts[1]
                
                if subcommand == "RESTOCK":
                    if len(parts) < 3:
                        print("INVALID COMMAND")
                    else:
                        product_name = parts[2]
                        if product_name in PRODUCT_MAP:
                            vm.restock_product(PRODUCT_MAP[product_name])
                        else:
                            print("INVALID PRODUCT")
                            
                elif subcommand == "COLLECT":
                    # Collect revenue
                    # Note: collect_revenue returns float and updates display
                    vm.collect_revenue()
                    
                elif subcommand == "PRICE":
                    if len(parts) < 4:
                        print("INVALID COMMAND")
                    else:
                        product_name = parts[2]
                        try:
                            price = float(parts[3])
                            if product_name in PRODUCT_MAP:
                                vm.update_price(PRODUCT_MAP[product_name], price)
                            else:
                                print("INVALID PRODUCT")
                        except ValueError:
                            print("INVALID PRICE")
                else:
                    print("INVALID COMMAND")
                    
        else:
            print("INVALID COMMAND")
            
        # Always show display state after command
        print(f"Display: {vm.display}")

if __name__ == "__main__":
    main()
