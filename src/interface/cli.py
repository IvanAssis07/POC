import sys
from ..domain.vending_machine import VendingMachine

class VendingMachineCLI:
    def __init__(self, vm: VendingMachine):
        self.vm = vm

    def run(self):
        print(self.vm.display)
        while True:
            try:
                command = input("> ")
                output = self.process_command(command)
                print(output)
            except (EOFError, KeyboardInterrupt):
                break

    def process_command(self, command_str: str) -> str:
        parts = command_str.strip().split()
        if not parts:
            return self.vm.display

        cmd = parts[0].upper()
        args = parts[1:]

        if cmd == "EXIT":
            self.vm.return_coins()
            print("GOODBYE")
            sys.exit()
            return "GOODBYE" # Unreachable if sys.exit works, but for testing logic

        if cmd == "INSERT":
            if args:
                self.vm.insert_coin(args[0])
            return self.vm.display

        if cmd == "SELECT":
            if args:
                self.vm.select_product(args[0])
            return self.vm.display

        if cmd == "RETURN" and len(args) > 0 and args[0].upper() == "COINS":
            self.vm.return_coins()
            return self.vm.display

        if cmd == "SERVICE":
            return self._handle_service(args)

        return "INVALID COMMAND"

    def _handle_service(self, args: list[str]) -> str:
        if not args:
            return "INVALID COMMAND"
        
        subcmd = args[0].upper()
        
        if subcmd == "RESTOCK" and len(args) > 1:
            return self.vm.service_restock(args[1])
            
        if subcmd == "COLLECT":
            return self.vm.service_collect()
            
        if subcmd == "PRICE" and len(args) > 2:
            try:
                price = float(args[2])
                return self.vm.service_price(args[1], price)
            except ValueError:
                return "INVALID PRICE"
                
        return "INVALID COMMAND"
