# Vending Machine Kata (Extended for POC)

Inspired by [https://github.com/guyroyse/vending-machine-kata](https://github.com/guyroyse/vending-machine-kata)

In this exercise you will build the brains of a vending machine **and a Command Line Interface (CLI)** to interact with it. It will accept money, make change, maintain inventory, and dispense products.

The point of this kata is to provide a larger than trivial exercise that can be used to practice TDD versus Conventional approaches. A significant portion of the effort will be in determining what tests should be written and how to verify the system manually.

## Interface Specifications (CLI)

To ensure the system can be manually verified and tested via scripts, the application must run in the terminal and accept standard commands.

**Input Format:** Case-insensitive commands. **Output Format:** The system should print the current **DISPLAY** message after every command.

### Valid Commands:

* `INSERT <coin>`: Inserts a coin (valid: nickel, dime, quarter, penny).  
* `SELECT <product>`: Selects a product (valid: cola, chips, candy).  
* `RETURN COINS`: Returns inserted money.  
* `SERVICE RESTOCK <product>`: Admin command to refill inventory.  
* `SERVICE COLLECT`: Admin command to withdraw revenue.  
* `SERVICE PRICE <product> <price>`: Admin command to change price.  
* `EXIT`: Terminates the application.

**Example Interaction:**

\> INSERT QUARTER

$0.25

\> INSERT QUARTER

$0.50

\> SELECT CHIPS

THANK YOU

\> (Automatic verify of display after dispensing)

INSERT COIN

# Features (Consumer)

## Accept Coins

As a vendor I want a vending machine that accepts coins So that I can collect money from the customer

The vending machine will accept valid coins (nickels, dimes, and quarters) and reject invalid ones (pennies). When a valid coin is inserted the amount of the coin will be added to the current amount and the display will be updated. When there are no coins inserted, the machine displays INSERT COIN. Rejected coins are placed in the coin return.

NOTE: The temptation here will be to create Coin objects that know their value. However, this is not how a real vending machine works. Instead, it identifies coins by their weight and size and then assigns a value to what was inserted. You will need to do something similar. This can be simulated using strings, constants, enums, symbols, or something of that nature.

## Select Product

As a vendor I want customers to select products So that I can give them an incentive to put money in the machine

There are three products: cola for $1.00, chips for $0.50, and candy for $0.65. When the respective button is pressed and enough money has been inserted, the product is dispensed and the machine displays THANK YOU. If the display is checked again, it will display INSERT COIN and the current amount will be set to $0.00. If there is not enough money inserted then the machine displays PRICE and the price of the item and subsequent checks of the display will display either INSERT COIN or the current amount as appropriate.

## Make Change

As a vendor I want customers to receive correct change So that they will use the vending machine again

When a product is selected that costs less than the amount of money in the machine, then the remaining amount is placed in the coin return.

## Return Coins

As a customer I want to have my money returned So that I can change my mind about buying stuff from the vending machine

When the return coins button is pressed, the money the customer has placed in the machine is returned and the display shows INSERT COIN.

## Sold Out

As a customer I want to be told when the item I have selected is not available So that I can select another item

When the item selected by the customer is out of stock, the machine displays SOLD OUT. If the display is checked again, it will display the amount of money remaining in the machine or INSERT COIN if there is no money in the machine.

## Exact Change Only

As a customer I want to be told when exact change is required So that I can determine if I can buy something with the money I have before inserting it

When the machine is not able to make change with the money in the machine for any of the items that it sells, it will display EXACT CHANGE ONLY instead of INSERT COIN.

## Features (Service & Admin)

These features introduce a "Service Mode" or administrative capabilities, simulating the maintenance lifecycle of the machine.

## Restock Inventory

As a service technician I want to be able to refill the inventory of a specific product So that the machine can continue selling items that were Sold Out

The machine should provide a way to increment the stock count for a specific product (Cola, Chips, or Candy) without resetting the machine. After restocking, the machine should no longer display SOLD OUT for that item.

## Collect Revenue

As a service technician I want to collect the accumulated revenue without removing the change reservoir So that I can extract profits while leaving coins for making change

The machine maintains two logical piles of money:

The current transaction (inserted by customer).

The stored bank (coins kept for making change and previous sales).

The technician should be able to withdraw the revenue generated from sales. Crucially, the machine must ensure enough coins remain to Make Change (or the logic for "Exact Change Only" must be re-evaluated after collection). Simplification for Kata: You may simply reset the "revenue" counter to zero and return the total amount collected, assuming the physical coins for change remain separate or are managed by a simpler heuristic.

## Update Product Price

As a service technician I want to update the price of a product So that I can adjust for market fluctuations

The technician should be able to set a new price for any product.

- If a customer has already inserted money but not selected a product, the new price applies immediately.

- The display logic (PRICE \<amount\>) must reflect the new value when a customer selects that product with insufficient funds.
