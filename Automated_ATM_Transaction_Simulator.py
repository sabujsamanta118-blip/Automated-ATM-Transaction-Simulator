"""
ATM Simulator - College Python Project
--------------------------------------
Objective : Use while loops and nested if-else conditionals to simulate ATM operations.
Features  : PIN login (3 attempts), balance enquiry, deposit, withdraw,
            mini statement, PIN change, input validation, break-based exit.
"""

# ---------- Account data ----------
account_holder = "Mr. Sabuj Samanta"
pin = "1234"
balance = 5000.00
transactions = []          # stores the history of operations

MAX_ATTEMPTS = 3
WITHDRAW_LIMIT = 20000     # per-transaction limit
MIN_BALANCE = 500          # balance that must remain in the account


def read_amount(prompt):
    """Keep asking until the user enters a valid positive number."""
    while True:
        text = input(prompt).strip()
        try:
            value = float(text)
            if value > 0:
                return value
            print("  Amount must be greater than zero.")
        except ValueError:
            print("  Invalid input! Please enter numbers only.")


# ---------- Step 1: PIN authentication ----------
print("=" * 40)
print("      WELCOME TO PYTHON BANK ATM")
print("=" * 40)

attempts = 0
authenticated = False

while attempts < MAX_ATTEMPTS:
    entered = input("Enter your 4-digit PIN: ").strip()

    if entered.isdigit() and len(entered) == 4:
        if entered == pin:
            authenticated = True
            print(f"\nLogin successful. Hello, {account_holder}!")
            break                                   # correct PIN -> leave loop
        else:
            attempts += 1
            remaining = MAX_ATTEMPTS - attempts
            if remaining > 0:
                print(f"  Wrong PIN! {remaining} attempt(s) left.")
            else:
                print("  Wrong PIN! Card blocked.")
    else:
        attempts += 1
        print("  PIN must be exactly 4 digits.")

# ---------- Step 2: Main menu ----------
if authenticated:
    while True:
        print("\n------------- MAIN MENU -------------")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Mini Statement")
        print("5. Change PIN")
        print("6. Exit")
        choice = input("Select an option (1-6): ").strip()

        if choice == "1":
            print(f"\nCurrent balance: Rs. {balance:.2f}")

        elif choice == "2":
            amount = read_amount("Enter amount to deposit: Rs. ")
            balance += amount
            transactions.append(f"Deposited  Rs. {amount:.2f} | Balance: Rs. {balance:.2f}")
            print(f"Rs. {amount:.2f} deposited successfully.")

        elif choice == "3":
            amount = read_amount("Enter amount to withdraw: Rs. ")

            if amount > WITHDRAW_LIMIT:
                print(f"  Limit exceeded! Max per transaction is Rs. {WITHDRAW_LIMIT}.")
            else:
                if amount > balance:
                    print("  Insufficient balance!")
                else:
                    if balance - amount < MIN_BALANCE:
                        print(f"  Cannot withdraw. Minimum balance of Rs. {MIN_BALANCE} must be maintained.")
                    else:
                        balance -= amount
                        transactions.append(f"Withdrew   Rs. {amount:.2f} | Balance: Rs. {balance:.2f}")
                        print(f"Please collect your cash: Rs. {amount:.2f}")

        elif choice == "4":
            print("\n------- MINI STATEMENT (last 5) -------")
            if len(transactions) == 0:
                print("No transactions yet.")
            else:
                for record in transactions[-5:]:
                    print(record)

        elif choice == "5":
            old = input("Enter current PIN: ").strip()
            if old == pin:
                new = input("Enter new 4-digit PIN: ").strip()
                if new.isdigit() and len(new) == 4:
                    if new != pin:
                        confirm = input("Confirm new PIN: ").strip()
                        if confirm == new:
                            pin = new
                            print("PIN changed successfully.")
                        else:
                            print("  PINs do not match. PIN not changed.")
                    else:
                        print("  New PIN cannot be the same as the old PIN.")
                else:
                    print("  PIN must be exactly 4 digits.")
            else:
                print("  Incorrect current PIN.")

        elif choice == "6":
            print(f"\nThank you for banking with us, {account_holder}. Goodbye!")
            break                                   # exit the menu loop

        else:
            print("  Invalid option! Please choose between 1 and 6.")
else:
    print("\nToo many failed attempts. Please contact your bank.")