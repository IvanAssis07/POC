"""
Vending Machine CLI - Conventional Implementation
Command line interface for the vending machine
"""

from src.domain.vending_machine import VendingMachine


class VendingMachineCLI:
    """Command line interface for vending machine operations."""

    def __init__(self):
        self.machine = VendingMachine()

    def process_command(self, command: str) -> str:
        """Process a user command and return the display message."""
        command = command.strip().upper()

        if command.startswith("INSERT "):
            coin_type = command[7:].lower()  # Remove "INSERT "
            self.machine.insert_coin(coin_type)
        elif command == "RETURN COINS":
            # For now, just clear balance (will implement fully later)
            self.machine.balance = 0.0
            self.machine.display = "INSERT COIN"
        elif command == "EXIT":
            return "GOODBYE"
        else:
            # Invalid command - display remains unchanged
            pass

        return self.machine.get_display()

    def run(self):
        """Run the CLI in interactive mode."""
        print("Vending Machine CLI")
        print("Commands: INSERT <coin>, RETURN COINS, EXIT")
        print("Valid coins: NICKEL, DIME, QUARTER")
        print()

        while True:
            display = self.machine.get_display()
            print(f"Display: {display}")

            # Show coin return if any
            coin_return = self.machine.get_coin_return()
            if coin_return:
                print(f"Coin Return: {', '.join(coin_return)}")
                self.machine.clear_coin_return()

            try:
                command = input("> ").strip()
                if not command:
                    continue

                result = self.process_command(command)
                if result == "GOODBYE":
                    print("GOODBYE")
                    break

            except KeyboardInterrupt:
                print("\nGOODBYE")
                break
            except EOFError:
                print("\nGOODBYE")
                break


if __name__ == "__main__":
    cli = VendingMachineCLI()
    cli.run()