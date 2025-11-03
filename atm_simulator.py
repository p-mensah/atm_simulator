# Python Project Assignment: ATM Simulator
#
# This project will help you practice Python fundamentals such as loops, conditionals, operations, and functions. You will build a simple ATM Simulator with features like checking balance, deposits, withdrawals, receipts, and transaction history.
#
# Core Functionalities
# User Authentication (PIN-based login).
# Main Menu with options (Balance, Deposit, Withdraw, Transaction History, Exit).
# Check Balance: Display current balance.
# Deposit Money: Add to balance, reject negative or zero amounts.
# Withdraw Money: Subtract from balance if enough funds, reject invalid withdrawals.
# Exit: Gracefully end the program.
#
#
# Bonus Features
# Transaction History: Keep a list of deposits and withdrawals with timestamps.
# Receipt Generator: Print a simple receipt after each transaction (showing type, amount, and balance).
# Daily Withdrawal Limit: Restrict withdrawals beyond a set daily limit.
#
#
# Implementation Steps
# Step 1: Start with a fixed balance and a PIN. Ask the user to log in.
# Step 2: Create a loop that displays a menu until the user chooses Exit.
# Step 3: Write separate functions for check_balance, deposit, withdraw, show_menu.
# Step 4: Add transaction history as a list. Each transaction should record type, amount, balance, and timestamp.
# Step 5: After deposit/withdraw, print a simple 'receipt' showing details of the transaction.
# Example Receipt Layout
# --------------------------
#       ATM RECEIPT
# Transaction: Deposit
# Amount: 100
# Balance: 500
# Date: 2025-08-17



# MY Flow:

# Welcome Screen: User enters their name
# Greeting: "Hello [Name]!" is displayed
# PIN Authentication: User enters PIN (with attempts counter)
# Success Message: "Login successful! Welcome [Name]!"
# Main Menu: Shows "Welcome [Name]" in header
# Receipts: Include account holder name
# Exit: Personalized goodbye message


import datetime
import os

# Global variables to store ATM state
balance = 1000.0
pin = "1234"
transaction_history = []
user_name = ""

def clear_screen():
    """Clears the console screen for a cleaner user interface.

    This function uses 'os.system' to call the appropriate clear screen
    command based on the operating system ('cls' for Windows, 'clear'
    for others).
    """
    os.system('cls' if os.name == 'nt' else 'clear')

def authenticate():
    """Handles user authentication by verifying the entered PIN.

    Prompts the user for their name and a PIN. The user has a limited
    number of attempts to enter the correct PIN.

    Returns:
        bool: True if the user is successfully authenticated, False otherwise.
    """
    global user_name

    print("=" * 40)
    print("      WELCOME TO ATM SIMULATOR")
    print("=" * 40)

    # Get user name
    user_name = input("enter your name: ")
    print(f"hello {user_name}!")

    attempts = 3
    while attempts > 0:
        entered_pin = input(f"\nenter your pin ({attempts} attempts remaining): ")

        if entered_pin == pin:
            print(f"\nlogin successful! welcome {user_name}!")
            input("press enter to continue...")
            return True
        else:
            attempts -= 1
            if attempts > 0:
                print(f"incorrect pin. {attempts} attempts remaining.")
            else:
                print("too many incorrect attempts. access denied.")
                return False

    return False

def show_menu():
    """Displays the main menu of the ATM simulator.

    The menu provides options for checking balance, depositing, withdrawing,
    viewing transaction history, changing the PIN, and exiting.
    """
    global user_name

    clear_screen()
    print("=" * 40)
    print("           ATM MAIN MENU")
    print(f"         Welcome {user_name}")
    print("=" * 40)
    print("1. check balance")
    print("2. deposit money")
    print("3. withdraw money")
    print("4. transaction history")
    print("5. change pin")
    print("6. exit")
    print("=" * 40)

def check_balance():
    """Displays the current account balance.

    Retrieves the global balance and presents it to the user, formatted to
    two decimal places. It then waits for user input to return to the menu
    or exit.
    """
    global balance

    clear_screen()
    print("=" * 40)
    print("         BALANCE INQUIRY")
    print("=" * 40)
    print(f"current balance: ₵{balance:.2f}")
    print("=" * 40)

    while True:
        choice = input("enter 'm' to return to main menu or 'e' to exit: ").lower()
        if choice == 'm':
            return
        elif choice == 'e':
            exit_program()
        else:
            print("invalid choice. please enter 'm' for main menu or 'e' to exit.")

def deposit():
    """Handles the process of depositing money into the account.

    Prompts the user for a deposit amount, validates it to ensure it's a
    positive number, updates the account balance, records the transaction,
    and prints a receipt.
    """
    global balance, transaction_history

    clear_screen()
    print("=" * 40)
    print("           DEPOSIT MONEY")
    print("=" * 40)

    try:
        amount = float(input("enter deposit amount: ₵"))

        if amount <= 0:
            print("invalid amount. please enter a positive number.")
            while True:
                choice = input("enter 'm' to return to main menu or 'e' to exit: ").lower()
                if choice == 'm':
                    return
                elif choice == 'e':
                    exit_program()
                else:
                    print("invalid choice. please enter 'm' for main menu or 'e' to exit.")
            return

        # Update balance
        balance += amount

        # Record transaction
        transaction = {
            'type': 'deposit',
            'amount': amount,
            'balance': balance,
            'timestamp': datetime.datetime.now()
        }
        transaction_history.append(transaction)

        # Print receipt
        print_receipt(transaction)

    except ValueError:
        print("invalid input. please enter a valid number.")
        while True:
            choice = input("enter 'm' to return to main menu or 'e' to exit: ").lower()
            if choice == 'm':
                return
            elif choice == 'e':
                exit_program()
            else:
                print("invalid choice. please enter 'm' for main menu or 'e' to exit.")

def withdraw():
    """Handles the process of withdrawing money from the account.

    Prompts the user for a withdrawal amount, validates it, checks for
    sufficient funds, updates the account balance, records the transaction,
    and prints a receipt.
    """
    global balance, transaction_history

    clear_screen()
    print("=" * 40)
    print("          WITHDRAW MONEY")
    print("=" * 40)

    print(f"current balance: ₵{balance:.2f}")

    try:
        amount = float(input("enter withdrawal amount: ₵"))

        if amount <= 0:
            print("invalid amount. please enter a positive number.")
            while True:
                choice = input("enter 'm' to return to main menu or 'e' to exit: ").lower()
                if choice == 'm':
                    return
                elif choice == 'e':
                    exit_program()
                else:
                    print("invalid choice. please enter 'm' for main menu or 'e' to exit.")
            return

        # Check if sufficient balance
        if amount > balance:
            print("insufficient funds.")
            while True:
                choice = input("enter 'm' to return to main menu or 'e' to exit: ").lower()
                if choice == 'm':
                    return
                elif choice == 'e':
                    exit_program()
                else:
                    print("invalid choice. please enter 'm' for main menu or 'e' to exit.")
            return

        # Process withdrawal
        balance -= amount

        # Record transaction
        transaction = {
            'type': 'withdrawal',
            'amount': amount,
            'balance': balance,
            'timestamp': datetime.datetime.now()
        }
        transaction_history.append(transaction)

        # Print receipt
        print_receipt(transaction)

    except ValueError:
        print("invalid input. please enter a valid number.")
        while True:
            choice = input("enter 'm' to return to main menu or 'e' to exit: ").lower()
            if choice == 'm':
                return
            elif choice == 'e':
                exit_program()
            else:
                print("invalid choice. please enter 'm' for main menu or 'e' to exit.")

def show_transaction_history():
    """Displays the user's transaction history.

    Shows a formatted list of the most recent transactions, including the
    date, time, type, amount, and resulting balance for each.
    """
    global transaction_history

    clear_screen()
    print("=" * 50)
    print("           TRANSACTION HISTORY")
    print("=" * 50)

    if len(transaction_history) == 0:
        print("no transactions found.")
    else:
        print("date         time     type         amount     balance")
        print("-" * 50)

        # Show last 10 transactions
        recent_transactions = transaction_history[-10:]
        for transaction in recent_transactions:
            date_str = transaction['timestamp'].strftime("%Y-%m-%d")
            time_str = transaction['timestamp'].strftime("%H:%M:%S")
            transaction_type = transaction['type']
            amount = transaction['amount']
            balance_at_time = transaction['balance']

            print(f"{date_str} {time_str} {transaction_type:<12} ₵{amount:<9.2f} ₵{balance_at_time:<9.2f}")

    print("=" * 50)

    while True:
        choice = input("enter 'm' to return to main menu or 'e' to exit: ").lower()
        if choice == 'm':
            return
        elif choice == 'e':
            exit_program()
        else:
            print("invalid choice. please enter 'm' for main menu or 'e' to exit.")

def print_receipt(transaction):
    """Prints a receipt for a given transaction.

    Args:
        transaction (dict): A dictionary containing transaction details,
                            including 'type', 'amount', 'balance', and
                            'timestamp'.
    """
    global user_name

    print("\n" + "=" * 30)
    print("        ATM RECEIPT")
    print("=" * 30)
    print(f"account holder: {user_name}")
    print(f"transaction: {transaction['type']}")
    print(f"amount: ₵{transaction['amount']:.2f}")
    print(f"new balance: ₵{transaction['balance']:.2f}")
    print(f"date: {transaction['timestamp'].strftime('%Y-%m-%d')}")
    print(f"time: {transaction['timestamp'].strftime('%H:%M:%S')}")
    print("=" * 30)
    print("thank you for using our atm!")
    print("=" * 30)

    while True:
        choice = input("\nenter 'm' to return to main menu or 'e' to exit: ").lower()
        if choice == 'm':
            return
        elif choice == 'e':
            exit_program()
        else:
            print("invalid choice. please enter 'm' for main menu or 'e' to exit.")

def change_pin():
    """Allows the user to change their PIN.

    The user must first enter their current PIN correctly. Then, they are
    prompted to enter and confirm a new 4-digit PIN.
    """
    global pin

    clear_screen()
    print("=" * 40)
    print("           CHANGE PIN")
    print("=" * 40)

    current_pin = input("enter current pin: ")
    if current_pin != pin:
        print("incorrect current pin.")
        while True:
            choice = input("enter 'm' to return to main menu or 'e' to exit: ").lower()
            if choice == 'm':
                return
            elif choice == 'e':
                exit_program()
            else:
                print("invalid choice. please enter 'm' for main menu or 'e' to exit.")
        return

    new_pin = input("enter new pin (4 digits): ")
    if len(new_pin) != 4 or not new_pin.isdigit():
        print("pin must be exactly 4 digits.")
        while True:
            choice = input("enter 'm' to return to main menu or 'e' to exit: ").lower()
            if choice == 'm':
                return
            elif choice == 'e':
                exit_program()
            else:
                print("invalid choice. please enter 'm' for main menu or 'e' to exit.")
        return

    confirm_pin = input("confirm new pin: ")
    if new_pin != confirm_pin:
        print("pins do not match.")
        while True:
            choice = input("enter 'm' to return to main menu or 'e' to exit: ").lower()
            if choice == 'm':
                return
            elif choice == 'e':
                exit_program()
            else:
                print("invalid choice. please enter 'm' for main menu or 'e' to exit.")
        return

    pin = new_pin
    print("pin changed successfully!")
    while True:
        choice = input("enter 'm' to return to main menu or 'e' to exit: ").lower()
        if choice == 'm':
            return
        elif choice == 'e':
            exit_program()
        else:
            print("invalid choice. please enter 'm' for main menu or 'e' to exit.")

def exit_program():
    """Exits the ATM simulator program.

    Displays a goodbye message to the user before terminating the
    application.
    """
    global user_name

    clear_screen()
    print("=" * 40)
    print(f"thank you for using our atm, {user_name}!")
    print("have a great day!")
    print("=" * 40)
    exit()

def main():
    """The main function to run the ATM simulator.

    This function orchestrates the application flow, starting with user
    authentication and then entering the main loop to display the menu
    and handle user selections.
    """
    global user_name

    print("starting atm simulator...")

    # Authentication
    if not authenticate():
        return

    # Main program loop
    while True:
        show_menu()

        try:
            choice = input("select an option (1-6): ")

            if choice == '1':
                check_balance()
            elif choice == '2':
                deposit()
            elif choice == '3':
                withdraw()
            elif choice == '4':
                show_transaction_history()
            elif choice == '5':
                change_pin()
            elif choice == '6':
                exit_program()
            else:
                print("invalid option. please select 1-6.")
                while True:
                    choice = input("enter 'm' to return to main menu or 'e' to exit: ").lower()
                    if choice == 'm':
                        break
                    elif choice == 'e':
                        exit_program()
                    else:
                        print("invalid choice. please enter 'm' for main menu or 'e' to exit.")

        except KeyboardInterrupt:
            print("\n\nsession terminated by user.")
            break
        except Exception as e:
            print(f"an error occurred: {e}")
            input("press enter to continue...")

# Run the program
if __name__ == "__main__":
    main()