import csv
import os

os.makedirs("data", exist_ok=True)

accounts = [
    ["2001", "zishan", "Savings Account", "7500.00"]
]

transactions = [
    ["2001", "zishan", "Deposit", "500.00", "10500.00"],
    ["2001", "zishan", "Withdrawal", "3000.00", "7500.00"]
]

with open("data/accounts.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["account_no", "name", "account_type", "balance"])
    writer.writerows(accounts)

with open("data/transactions.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["account_no", "name", "type", "amount", "balance"])
    writer.writerows(transactions)

with open("data/sample_transactions.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["account_no", "name", "type", "amount", "balance"])
    writer.writerows(transactions)

print("Sample data has been created.")
