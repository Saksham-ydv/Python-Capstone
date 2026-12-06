from models import SavingsAccount, CurrentAccount, InsufficientBalanceError
from storage import load_accounts, save_accounts, add_transaction, load_transactions
from analysis import show_summary, create_charts

def get_amount():
    try:
        amount = float(input("Enter amount: ₹"))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return None
        return amount
    except ValueError:
        print("Please enter a valid number.")
        return None

def main():
    accounts = load_accounts()
    while True:
        print("\n===== BANK MANAGEMENT SYSTEM =====")
        print("1. Create account")
        print("2. Deposit money")
        print("3. Withdraw money")
        print("4. Check balance")
        print("5. Show all accounts")
        print("6. Transaction analysis")
        print("7. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            name = input("Account holder name: ").strip()
            if not name:
                print("Name cannot be empty.")
                continue
            account_type = input("Account type (savings/current): ").strip().lower()
            account_no = str(max([int(a.account_no) for a in accounts], default=1000) + 1)
            if account_type == "savings":
                account = SavingsAccount(account_no, name)
            elif account_type == "current":
                account = CurrentAccount(account_no, name)
            else:
                print("Choose savings or current.")
                continue
            accounts.append(account)
            save_accounts(accounts)
            print(f"Account created. Your account number is {account_no}")

        elif choice in ("2", "3"):
            account_no = input("Enter account number: ").strip()
            account = next((a for a in accounts if a.account_no == account_no), None)
            if account is None:
                print("Account not found.")
                continue
            amount = get_amount()
            if amount is None:
                continue
            try:
                if choice == "2":
                    account.deposit(amount)
                    transaction_type = "Deposit"
                else:
                    account.withdraw(amount)
                    transaction_type = "Withdrawal"
                save_accounts(accounts)
                add_transaction(account_no, transaction_type, amount)
                print("Transaction completed.")
                print(f"Available balance: ₹{account.balance:.2f}")
            except InsufficientBalanceError as error:
                print(error)

        elif choice == "4":
            account_no = input("Enter account number: ").strip()
            account = next((a for a in accounts if a.account_no == account_no), None)
            if account:
                print(f"Account holder: {account.name}")
                print(f"Account type: {account.account_type}")
                print(f"Balance: ₹{account.balance:.2f}")
            else:
                print("Account not found.")

        elif choice == "5":
            if not accounts:
                print("No accounts have been created yet.")
            for account in accounts:
                print(f"{account.account_no} | {account.name} | {account.account_type} | ₹{account.balance:.2f}")

        elif choice == "6":
            transactions = load_transactions()
            show_summary(transactions)
            create_charts(transactions)

        elif choice == "7":
            print("Thank you for using the bank system.")
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()
