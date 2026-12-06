from models import SavingsAccount, CurrentAccount, InsufficientBalanceError
from storage import load_accounts, save_accounts, add_transaction, load_transactions
from analysis import show_summary, create_charts


def find_account(accounts, account_no):
    for account in accounts:
        if account.account_no == account_no:
            return account
    return None


def main():
    accounts = load_accounts()

    while True:
        print("\n===== BANK MANAGEMENT SYSTEM =====")
        print("===== by coder (saksham) =====")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Balance")
        print("5. Display Accounts")
        print("6. Analyze Transactions")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            account_no = input("Enter account number: ").strip()
            if not account_no or find_account(accounts, account_no):
                print("Invalid or already existing account number.")
                continue

            name = input("Enter account holder name: ").strip()
            if not name:
                print("Name cannot be empty.")
                continue

            try:
                opening_balance = float(input("Enter opening balance: "))
                if opening_balance < 0:
                    print("Opening balance cannot be negative.")
                    continue
            except ValueError:
                print("Please enter a valid balance.")
                continue

            print("1. Savings Account")
            print("2. Current Account")
            account_type = input("Choose account type: ").strip()

            if account_type == "1":
                account = SavingsAccount(account_no, name, opening_balance)
            elif account_type == "2":
                account = CurrentAccount(account_no, name, opening_balance)
            else:
                print("Invalid account type.")
                continue

            accounts.append(account)
            save_accounts(accounts)
            print("Account created successfully!")

        elif choice in ("2", "3"):
            account_no = input("Enter account number: ").strip()
            account = find_account(accounts, account_no)

            if account is None:
                print("Account not found.")
                continue

            try:
                amount = float(input("Enter deposit amount: " if choice == "2" else "Enter withdrawal amount: "))
                if choice == "2":
                    account.deposit(amount)
                    transaction_type = "Deposit"
                else:
                    account.withdraw(amount)
                    transaction_type = "Withdrawal"

                save_accounts(accounts)
                add_transaction(account, transaction_type, amount)
                print("Deposit successful" if choice == "2" else "Withdrawal successful")
            except ValueError as error:
                print(error)
            except InsufficientBalanceError as error:
                print(error)

        elif choice == "4":
            account_no = input("Enter account number: ").strip()
            account = find_account(accounts, account_no)

            if account:
                print(f"Name: {account.name}")
                print(f"Account Type: {account.account_type()}")
                print(f"Balance: Rs. {account.get_balance():.2f}")
            else:
                print("Account not found.")

        elif choice == "5":
            if not accounts:
                print("No accounts found.")
            for account in accounts:
                print(account.account_no, account.name, account.account_type(), account.get_balance())

        elif choice == "6":
            transactions = load_transactions()
            show_summary(transactions)
            create_charts(transactions)

        elif choice == "7":
            print("Thank you for using Bank Management System.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
